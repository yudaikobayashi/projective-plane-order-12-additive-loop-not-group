#!/bin/bash
# Detached follow-up (started at Idle priority; children inherit it). Writes sol/pipeline.log.
# As run on 2026-12-24/25, except: the working directory is now the script's own folder (was an absolute path)
# and the last line, which appended the log to a private notes file, is removed.
# Needs tools/drat-trim.exe and cc2.exe (= cc.cpp linked with CaDiCaL 1.9.5) in this folder.
cd "$(dirname "$0")"
P=sol/pipeline.log
O="lucky=0 elim=0 probe=0 subsume=0 vivify=0 walk=0 ternary=0 decompose=0 rephase=0"
log() { echo "$(date '+%m-%d %H:%M') $*" | tee -a $P; }
log "pipeline start (pid $$)"
# --- A4 full (no symmetry) chunks: check proofs when done
(
  for j in 0 1 2 3 4 5; do
    until grep -q final sol/ch_A4_$j.log 2>/dev/null; do sleep 300; done
    r=$(tail -1 sol/ch_A4_$j.log)
    v=$(tools/drat-trim.exe chunks/A4_$j.cnf proof/ch_A4_$j.drat -t 500000 | grep '^s ')
    log "A4 chunk $j: $r ; drat-trim: $v"
  done
  log "A4 no-symmetry chunks all checked"
) &
# --- A4 cover tree proof check is a separate drat-trim (sol/tree2_A4.dratcheck)
( until grep -q '^s ' sol/tree2_A4.dratcheck 2>/dev/null; do sleep 300; done; log "A4 cover tree: $(grep '^s ' sol/tree2_A4.dratcheck)" ) &
# --- D6: stars -> orbit reps -> 6 chunks -> cc -> drat-trim
until grep -q stars sol/stars_D6.out 2>/dev/null; do sleep 300; done
log "D6 $(cat sol/stars_D6.out) (old records: 1,158,678)"
python symstars.py D6 cnf/g2_D6.cnf.tr cubes/stars_D6.txt cubes/reps_D6.txt >> $P 2>&1
for j in 0 1 2 3 4 5; do python chunk.py cnf/g2_D6.cnf cubes/reps_D6.txt 6 $j chunks/D6reps_$j >> $P 2>&1; done
for j in 0 1 2 3 4 5; do ./cc2.exe chunks/D6reps_$j.cnf chunks/D6reps_$j.cubes proof/D6reps_$j.drat sol/D6reps_$j.log $O > sol/D6reps_$j.out 2>&1 & done
wait_cc() { for j in 0 1 2 3 4 5; do until grep -qE "final|SAT at|UNKNOWN" sol/D6reps_$j.log 2>/dev/null; do sleep 300; done; done; }
wait_cc
for j in 0 1 2 3 4 5; do
  r=$(tail -1 sol/D6reps_$j.log)
  v=$(tools/drat-trim.exe chunks/D6reps_$j.cnf proof/D6reps_$j.drat -t 500000 | grep '^s ')
  log "D6 reps chunk $j: $r ; drat-trim: $v"
done
wait
log "pipeline done"
