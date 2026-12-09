#!/bin/bash
# V4 queue job for vo-pamukkale-explained: graphics first (renders), then the reel. Stops on the first failure.
set -e
python "A:/CLAUDE WORK/reels/shorts/work/V4gfx/v4gfx.py" "C:/Users/taldo/Downloads/videos to edit/system/projects/vo-pamukkale-explained/gfx.json"
cd "/a/CLAUDE WORK/reels/shorts/tools" && python vo_build4.py "C:/Users/taldo/Downloads/videos to edit/system/projects/vo-pamukkale-explained/edit.json"
