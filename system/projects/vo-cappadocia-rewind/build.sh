#!/bin/bash
# V4 queue job for vo-cappadocia-rewind: graphics first (renders), then the reel. Stops on the first failure.
set -e
python "A:/CLAUDE WORK/reels/shorts/work/V4gfx/v4gfx.py" "C:/Users/taldo/Downloads/videos to edit/system/projects/vo-cappadocia-rewind/gfx.json"
cd "/a/CLAUDE WORK/reels/shorts/tools" && python vo_build4.py "C:/Users/taldo/Downloads/videos to edit/system/projects/vo-cappadocia-rewind/edit.json"
