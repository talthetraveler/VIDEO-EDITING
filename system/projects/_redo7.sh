#!/bin/bash
cd "/c/Users/taldo/Downloads/videos to edit/system/projects"
bash _unlut.sh
for s in pov-muslim-2112 pov-kenya pov-lebanese pov-yemen pov-ohio pov-germany pov-ct; do
  rm -f $s/BUILD-LOG.json      # sources changed: render every beat again, no --reuse
  bash _povbuild.sh $s; bash _capgate.sh $s
done
