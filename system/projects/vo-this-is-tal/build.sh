#!/bin/bash
# V4 queue job for vo-this-is-tal: graphics first (renders), then the reel. Stops on the first failure.
set -e
cd "/a/CLAUDE WORK/reels/shorts/gfx-kit" && { [ -f phone-scroll-list/out/v4-tal176.mp4 ] || python _shared/kit.py phone-scroll-list --params "C:/Users/taldo/Downloads/videos to edit/system/projects/vo-this-is-tal/scroll.json" --name v4-tal176; }
python "A:/CLAUDE WORK/reels/shorts/work/V4gfx/v4gfx.py" "C:/Users/taldo/Downloads/videos to edit/system/projects/vo-this-is-tal/gfx.json"
cd "/a/CLAUDE WORK/reels/shorts/tools" && python vo_build4.py "C:/Users/taldo/Downloads/videos to edit/system/projects/vo-this-is-tal/edit.json"
