#!/bin/bash
# run.sh NAME c1 c2 ... : run plane.exe for the listed cases (skips finished ones: out/NAME_c.txt containing DONE)
g=$1; shift
for c in "$@"; do
  if grep -q DONE out/${g}_$c.txt 2>/dev/null; then continue; fi
  nice -n 19 ./plane.exe tables/$g.txt tr/$g.txt orb/$g.txt $c out/${g}_$c.txt >> out/${g}.log
done
