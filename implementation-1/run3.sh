#!/bin/bash
# run3.sh NAME CASE K R : worker R of K for one case (depth-1 branches split by position mod K).
# Skips branches already in out2/NAME_CASE.txt.prog (old sequential run) and in its own out2/NAME_CASE_kK_rR.txt.prog (resume).
g=$1; c=$2; K=$3; R=$4
nice -n 19 ./plane3.exe tables/$g.txt tr/$g.txt orb/${g}_rank.txt $c out2/${g}_${c}_k${K}_r${R}.txt $K $R out2/${g}_$c.txt.prog >> out2/${g}_${c}_k${K}_r${R}.log
