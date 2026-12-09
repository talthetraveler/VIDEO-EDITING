import numpy as np
import pytest

from conftest import make_video


def unit(a):
    a = np.asarray(a, "float32")
    return a / np.linalg.norm(a, axis=-1, keepdims=True)


def test_windows_stay_between_2_and_5_seconds():
    from storyengine import config, indexer
    for n in (1.2, 2.0, 4.9, 5.1, 9.3, 601.7):
        w = indexer.windows(10.0, 10.0 + n)
        assert w
        assert abs(w[0][0] - 10.0) < 1e-6
        assert abs(max(e for _, e in w) - (10.0 + n)) < 0.51
        if n >= config.SEG_MIN:
            assert all(config.SEG_MIN <= e - s <= config.SEG_MAX for s, e in w)


def test_under_one_second_makes_no_window():
    from storyengine import indexer
    assert indexer.windows(0, 0.4) == []


def test_shot_edges_come_from_frame_changes():
    from storyengine import indexer
    a, b = unit([1, 0, 0, 0]), unit([0, 1, 0, 0])
    v = np.vstack([np.tile(a, (6, 1)), np.tile(b, (4, 1))])
    t = np.arange(10) / 2 + 0.25
    assert indexer.shots(t, v) == [(0, 6), (6, 10)]
    segs = indexer.segments_for(t, v, 5.0)
    assert {s[0] for s in segs} == {0, 1}
    assert segs[0][1] == 0.0 and abs(segs[-1][2] - 5.0) < 1e-6


def test_best_window_finds_the_moment_inside_a_long_clip():
    from storyengine import match
    d = 8
    rng = np.random.default_rng(1)
    t = np.arange(0, 1800, 0.5) + 0.25
    v = unit(rng.normal(size=(len(t), d)))
    target = unit(rng.normal(size=(3, d)))
    i = int(np.searchsorted(t, 873.0))
    for k in range(3):
        v[i + 2 * k:i + 2 * k + 2] = target[k]
    s, e, _ = match.best_window(t, v, target, 870.0, 878.0, 1800.0, 3.0)
    assert abs(s - 873.0) <= 0.5 and abs(e - s - 3.0) < 1e-6


def fake_cand(aid, score, shot=0):
    return {"source_asset_id": aid, "shot": shot, "similarity_score": score}


def test_assignment_never_reuses_a_shot_and_maximises_the_total():
    from storyengine import match
    per = [[fake_cand("a", .9), fake_cand("b", .8)], [fake_cand("a", .85), fake_cand("c", .5)]]
    out = match.assign(per)
    assert [o["source_asset_id"] for o in out] == ["b", "a"]


def test_two_shots_of_one_long_file_can_both_be_used():
    from storyengine import match
    out = match.assign([[fake_cand("a", .9, 0)], [fake_cand("a", .9, 7)]])
    assert all(out)


def test_low_scores_are_reported_as_gaps_not_filled():
    from storyengine import config, match
    out = match.assign([[fake_cand("a", config.LOW_CONFIDENCE - .01)], []])
    assert out == [None, None]


def test_final_score_ignores_uncomputed_parts_instead_of_guessing():
    from storyengine import match
    assert match._final({"semantic": .8, "camera": None}) == .8


def test_motion_reads_a_pan_and_a_static_shot():
    from storyengine import motion
    rng = np.random.default_rng(2)
    base = (rng.random((224, 448, 3)) * 255).astype("uint8")
    import cv2
    base = cv2.GaussianBlur(base, (9, 9), 0)
    moved = [base[:224, i * 10:i * 10 + 224] for i in range(6)]
    m = motion.flow_features(np.array(moved), 6.0)
    assert m["pan"] < -0.1 and abs(m["tilt"]) < 0.05
    assert motion.label(m) == "pan"
    still = motion.flow_features(np.array([base[:224, :224]] * 6), 6.0)
    assert motion.label(still) == "static"
    assert motion.similarity(m, m) > motion.similarity(m, still)


def test_stage_a_skips_clips_shorter_than_the_slot(env):
    from storyengine import config, match, store, vectors
    store.many("INSERT INTO assets(id,name,path,dur) VALUES(?,?,?,?)",
               [("short", "s", "x", 2.0), ("long", "l", "y", 60.0)])
    store.many("INSERT INTO segments(id,asset_id,shot,source_start,source_end) VALUES(?,?,?,?,?)",
               [(1, "short", 0, 0, 2), (2, "long", 0, 10, 14)])
    v = unit([[1, 0], [1, 0]])
    vectors.add("clip-b32", [1, 2], v)
    got = match.stage_a(v[0], "clip-b32", 5.0)
    assert [c["asset_id"] for c in got] == ["long"]


def test_stage_a_skips_excluded_assets(env):
    from storyengine import match, store, vectors
    store.many("INSERT INTO assets(id,name,path,dur,excluded) VALUES(?,?,?,?,?)",
               [("x", "s", "x", 20.0, 1)])
    store.run("INSERT INTO segments(id,asset_id,shot,source_start,source_end) VALUES(1,'x',0,0,4)")
    vectors.add("clip-b32", [1], unit([[1, 0]]))
    assert match.stage_a(unit([1, 0]), "clip-b32", 2.0) == []


def test_reindex_is_skipped_when_nothing_changed(env, tmp_path, monkeypatch):
    from storyengine import config, indexer, media, store
    f = tmp_path / "a.mp4"
    f.write_bytes(b"x" * 5000)
    store.run("INSERT INTO assets(id,name,path) VALUES('a','a.mp4',?)", (str(f),))
    h = media.quick_hash(f)
    store.run("INSERT INTO indexed VALUES('a','clip-b32',?,?,1,1,1)", (config.MODEL_VERSION, h))
    assert indexer.index_asset("a")["status"] == "current"
    monkeypatch.setattr(config, "MODEL_VERSION", "new")
    assert not indexer._is_current("a", "clip-b32", h)
    f.write_bytes(b"y" * 5000)
    assert media.quick_hash(f) != h


def test_scene_detection_on_known_cuts(tmp_path):
    from storyengine import reference
    f = make_video(tmp_path / "cuts.mp4", [("testsrc", 2), ("testsrc2", 3), ("smptebars", 2)])
    edges = reference.detect_shots(f)
    got = [e[0] for e in edges if e[1] == "cut"]
    assert len(got) == 2
    assert abs(got[0] - 2) < 0.1 and abs(got[1] - 5) < 0.1


def test_gates_fail_closed_without_rules(env):
    from storyengine import config, gates
    (config.KIT / "gates.json").unlink()
    with pytest.raises(gates.GatesMissing):
        gates.check("anything")


def test_gates_block_and_flag(env):
    from storyengine import gates
    assert gates.check("this is forbidden")["blocked"] == ["forbidden"]
    assert gates.check("be careful")["ask_first"] == ["careful"]
    assert gates.is_excluded_path(r"secretland\clips\a.mp4")
    assert not gates.is_excluded_path(r"otherland\a.mp4")
