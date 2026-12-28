#!/bin/bash
# run2.sh NAME c1 c2 ... : plane2.exe with orbits ordered by decreasing size (orb/NAME_rank.txt). Skips finished cases; unfinished ones resume from out2/NAME_c.txt.prog
g=$1; shift; mkdir -p out2
for c in "$@"; do
  if grep -q DONE out2/${g}_$c.txt 2>/dev/null; then continue; fi
  nice -n 19 ./plane2.exe tables/$g.txt tr/$g.txt orb/${g}_rank.txt $c out2/${g}_$c.txt >> out2/${g}_$c.log
done
