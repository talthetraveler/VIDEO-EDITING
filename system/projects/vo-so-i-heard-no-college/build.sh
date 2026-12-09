#!/bin/bash
# V4 queue job for vo-so-i-heard-no-college: graphics first (renders), then the reel. Stops on the first failure.
set -e
cd "/a/CLAUDE WORK/reels/shorts/gfx-kit" && { [ -f map-route/out/v4-nocollege-map.mp4 ] || python _shared/kit.py map-route --params "C:/Users/taldo/Downloads/videos to edit/system/projects/vo-so-i-heard-no-college/map.json" --name v4-nocollege-map; }
python "A:/CLAUDE WORK/reels/shorts/work/V4gfx/v4gfx.py" "C:/Users/taldo/Downloads/videos to edit/system/projects/vo-so-i-heard-no-college/gfx.json"
cd "/a/CLAUDE WORK/reels/shorts/tools" && python vo_build4.py "C:/Users/taldo/Downloads/videos to edit/system/projects/vo-so-i-heard-no-college/edit.json"
