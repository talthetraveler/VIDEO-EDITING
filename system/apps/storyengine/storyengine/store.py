"""SQLite storage. Every query lives here so another database can replace this file."""
import json
import sqlite3
import threading
import time

from . import config

_local = threading.local()

SCHEMA = """
CREATE TABLE IF NOT EXISTS assets(
  id TEXT PRIMARY KEY, name TEXT, path TEXT, bytes INTEGER, top TEXT, folder TEXT,
  country TEXT, camera TEXT, dur REAL, width INTEGER, height INTEGER, fps REAL,
  orientation TEXT, has_audio INTEGER, hdr INTEGER, content_hash TEXT,
  d TEXT, who TEXT, act TEXT, setting TEXT, tod TEXT, shot TEXT, place TEXT, book TEXT,
  star INTEGER, cinematic_ok INTEGER, kids INTEGER, dup_of TEXT, excluded INTEGER DEFAULT 0
);
CREATE INDEX IF NOT EXISTS assets_top ON assets(top);
CREATE INDEX IF NOT EXISTS assets_name ON assets(name, bytes);
CREATE VIRTUAL TABLE IF NOT EXISTS assets_fts USING fts5(id UNINDEXED, name, d, act, setting, place);
CREATE TABLE IF NOT EXISTS indexed(
  asset_id TEXT, model TEXT, model_version TEXT, content_hash TEXT, frames INTEGER,
  seconds REAL, at REAL, PRIMARY KEY(asset_id, model));
CREATE TABLE IF NOT EXISTS segments(
  id INTEGER PRIMARY KEY AUTOINCREMENT, asset_id TEXT, shot INTEGER,
  source_start REAL, source_end REAL, UNIQUE(asset_id, source_start, source_end));
CREATE INDEX IF NOT EXISTS seg_asset ON segments(asset_id);
CREATE TABLE IF NOT EXISTS motion(
  asset_id TEXT, source_start REAL, source_end REAL, vec TEXT,
  PRIMARY KEY(asset_id, source_start, source_end));
CREATE TABLE IF NOT EXISTS transcripts(
  id INTEGER PRIMARY KEY AUTOINCREMENT, asset_id TEXT, source TEXT, lang TEXT, text TEXT,
  words TEXT, UNIQUE(asset_id, source));
CREATE VIRTUAL TABLE IF NOT EXISTS transcripts_fts USING fts5(asset_id UNINDEXED, text);
CREATE TABLE IF NOT EXISTS refs(
  id TEXT PRIMARY KEY, url TEXT, path TEXT, template TEXT, at REAL);
CREATE TABLE IF NOT EXISTS experiences(
  id TEXT PRIMARY KEY, title TEXT, country TEXT, summary TEXT, source TEXT, locator TEXT,
  blocked TEXT, flags TEXT);
CREATE VIRTUAL TABLE IF NOT EXISTS experiences_fts USING fts5(id UNINDEXED, title, country, summary);
CREATE TABLE IF NOT EXISTS claims(
  id INTEGER PRIMARY KEY AUTOINCREMENT, experience_id TEXT, text TEXT, status TEXT,
  source_kind TEXT, source_ref TEXT, locator TEXT);
CREATE INDEX IF NOT EXISTS claims_exp ON claims(experience_id);
CREATE VIRTUAL TABLE IF NOT EXISTS claims_fts USING fts5(claim_id UNINDEXED, text);
CREATE TABLE IF NOT EXISTS corrections(
  id INTEGER PRIMARY KEY AUTOINCREMENT, claim_id INTEGER, old TEXT, new TEXT, note TEXT, at REAL);
CREATE TABLE IF NOT EXISTS projects(
  id TEXT PRIMARY KEY, kind TEXT, ref_id TEXT, experience_id TEXT, state TEXT, at REAL);
CREATE TABLE IF NOT EXISTS jobs(
  id INTEGER PRIMARY KEY AUTOINCREMENT, kind TEXT, payload TEXT, status TEXT DEFAULT 'queued',
  progress REAL DEFAULT 0, message TEXT, result TEXT, at REAL);
CREATE TABLE IF NOT EXISTS feedback(
  id INTEGER PRIMARY KEY AUTOINCREMENT, kind TEXT, target TEXT, before TEXT, after TEXT,
  note TEXT, at REAL);
CREATE TABLE IF NOT EXISTS llm_requests(
  id TEXT PRIMARY KEY, kind TEXT, payload TEXT, answer TEXT, status TEXT, at REAL);
"""


def conn():
    c = getattr(_local, "c", None)
    path = str(config.FAST / "storyengine.db")
    if c is None or getattr(_local, "path", None) != path:
        config.FAST.mkdir(parents=True, exist_ok=True)
        c = sqlite3.connect(path, timeout=60)
        c.row_factory = sqlite3.Row
        c.execute("PRAGMA journal_mode=WAL")
        c.execute("PRAGMA synchronous=NORMAL")
        c.executescript(SCHEMA)
        _local.c, _local.path = c, path
    return c


def q(sql, args=()):
    return [dict(r) for r in conn().execute(sql, args).fetchall()]


def one(sql, args=()):
    r = conn().execute(sql, args).fetchone()
    return dict(r) if r else None


def run(sql, args=()):
    c = conn()
    cur = c.execute(sql, args)
    c.commit()
    return cur.lastrowid


def many(sql, rows):
    c = conn()
    c.executemany(sql, rows)
    c.commit()


def asset(aid):
    return one("SELECT * FROM assets WHERE id=?", (aid,))


def add_job(kind, payload):
    return run("INSERT INTO jobs(kind,payload,at) VALUES(?,?,?)", (kind, json.dumps(payload), time.time()))


def set_job(jid, **k):
    sets = ",".join(f"{a}=?" for a in k)
    run(f"UPDATE jobs SET {sets} WHERE id=?", (*k.values(), jid))


def next_job():
    return one("SELECT * FROM jobs WHERE status='queued' ORDER BY id LIMIT 1")
