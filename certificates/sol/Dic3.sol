c --- [ banner ] -------------------------------------------------------------
c 
c CaDiCaL SAT Solver
c Copyright (c) 2016-2023 A. Biere, M. Fleury, N. Froleyks, K. Fazekas, F. Pollitt
c 
c Version 1.9.5
c g++-16.1.0
c Dec 24 2026 02:03:56
c 
c --- [ proof tracing ] ------------------------------------------------------
c 
c opening file to write 'proof\Dic3.drat'
c writing binary proof trace to 'proof\Dic3.drat'
c 
c --- [ parsing input ] ------------------------------------------------------
c 
c reading DIMACS file from 'cnf\Dic3.cnf'
c opening file to read 'cnf\Dic3.cnf'
c found 'p cnf 96480 3601570' header
c parsed 3601570 clauses in 1.91 seconds process time
c 
c --- [ options ] ------------------------------------------------------------
c 
c all options are set to their default value
c 
c --- [ solving ] ------------------------------------------------------------
c 
c time measured in process time since initialization
c 
c  seconds   reductions  redundant   irredundant
c          MB    restarts       trail        variables
c           level   conflicts       glue          remaining
c 
c *  1.92 478  0 0   0    0    0  0% 0 3601440 91480 95%
c {  1.92 479  0 0   0    0    0  0% 0 3601440 91480 95%
c -  2.62 344 13 1   8  303  227  6% 10 2525221 91480 95%
c }  2.66 344 13 1  18 1001  753  6% 9 2525221 91480 95%
c [  2.66 344  0 1  18 1001  753  0% 0 2525221 91480 95%
c O  2.66 344 22 1  18 1002  754  9% 7 2525221 91480 95%
c -  3.28 246 22 2  18 1744 1311  9% 13 2525221 91480 95%
c ]  3.31 247 19 2  19 3001 2426  8% 11 2525221 91480 95%
c {  3.31 247 13 2  19 3001 2426  6% 9 2525221 91480 95%
c F  3.31 247 13 2  19 3003 2428  6% 9 2525221 91480 95%
c -  3.61 247 10 3  19 3907 2341  6% 7 2525221 91480 95%
c d  3.92 250  9 3  31 5000 2948  6% 7 2497921 77830 81%
c 2  4.62 264  9 3  31 5000 2956  6% 7 2377501 77830 81%
c p  4.98 273  9 3  31 5000 2978  6% 7 2377501 77829 81%
c #  5.59 266  9 3  41 6006 2717  1% 7 2377276 77829 81%
c i  5.59 268  9 3  42 6305 2877  1% 6 2377276 77828 81%
c -  5.86 265  9 4  58 6790 1134  1% 6 2377052 77828 81%
c }  5.88 268  8 4  58 7003 1247  1% 6 2377052 77828 81%
c [  5.88 268 19 4  58 7003 1247 10% 11 2377052 77828 81%
c i  5.88 269 18 4  59 7195 1334  9% 11 2377052 77827 81%
c 
c  seconds   reductions   redundant    irredundant
c          MB    restarts        trail         variables
c           level    conflicts       glue           remaining
c 
c I  6.00 291 20 4  60 10008 3708  5% 13 2377052 77827 81%
c -  6.25 273 20 5  61 10354 3336  4% 13 2376828 77827 81%
c s  6.44 144 20 5  61 10598 3547  4% 13 2376828 77827 81%
c v  8.22 269 20 5  61 10598 3547  4% 13 2376375 77827 81%
c w  8.34 269 20 5  61 10598 3528  4% 13 2376375 77826 81%
c ^  9.06 265 20 5  61 10598 3528  4% 13 2376151 77826 81%
c -  9.44 274 19 6  63 14632 4426  3% 13 2376151 77826 81%
c p 10.17 273 19 6  63 15002 4714  3% 13 2376151 77826 81%
c ] 10.31 265 19 6  63 15003 4715  3% 13 2376151 77826 81%
c { 10.31 265  8 6  63 15003 4715  1% 6 2376151 77826 81%
c B 10.33 267  9 6  64 15012 4724  1% 6 2376151 77826 81%
c i 10.42 271  8 6 103 16887 5753  1% 6 2376151 77825 81%
c i 10.50 272  8 6 157 18811 6719  1% 6 2376151 77824 81%
c - 10.88 260  8 7 171 19621 2548  1% 6 2375707 77824 81%
c i 10.89 262  8 7 171 19999 2686  1% 6 2375707 77823 81%
c W 11.30 270  8 7 211 21016 2847  1% 6 2375486 77823 81%
c i 11.31 270  8 7 215 21205 2949  1% 6 2375486 77822 81%
c i 11.33 270  8 7 228 22345 3463  1% 6 2375486 77821 81%
c i 11.39 270  7 7 255 23723 4112  1% 6 2375486 77820 81%
c i 11.42 270  7 7 283 24594 4511  1% 6 2375486 77819 81%
c 
c  seconds   reductions   redundant   irredundant
c          MB    restarts        trail        variables
c           level    conflicts       glue          remaining
c 
c - 11.73 275  7 8 307 25322 1417  1% 6 2374612 77819 81%
c i 11.77 275  7 8 341 26290 1903  1% 6 2374612 77818 81%
c i 11.78 275  7 8 355 27028 2284  1% 6 2374612 77817 81%
c i 11.80 275  7 8 365 27903 2757  1% 6 2374612 77816 81%
c F 11.80 275  7 8 365 28017 2840  1% 6 2374612 77816 81%
c i 11.84 275  7 8 398 28962 3299  1% 6 2374612 77815 81%
c i 11.86 275  7 8 399 29388 3505  1% 6 2374612 77814 81%
c p 12.64 284  7 8 415 30002 3794  1% 6 2374612 77814 81%
c i 12.80 261  7 8 415 30027 3799  1% 6 2374612 77813 81%
c v 14.91 274  7 8 421 30328 3971  1% 6 2373674 77813 81%
c w 14.98 274  7 8 421 30328 3971  1% 6 2373674 77813 81%
c ^ 15.88 272  7 8 421 30328 3971  1% 6 2372523 77813 81%
c i 15.89 272  7 8 421 30395 3989  1% 6 2372523 77812 81%
c i 15.89 272  7 8 432 30546 4070  1% 6 2372523 77811 81%
c i 15.91 273  7 8 437 30995 4258  1% 5 2372523 77810 81%
c } 15.92 273  7 8 437 31004 4264  1% 5 2372523 77810 81%
c [ 15.92 273 19 8 437 31004 4264  3% 13 2372523 77810 81%
c - 16.23 291 19 9 437 31736 1627  3% 13 2371896 77810 81%
c B 16.44 291 20 9 440 36021 5174  2% 13 2371896 77810 81%
c - 16.84 292 19 10 442 38863 6726  2% 13 2371896 77810 81%
c 
c  seconds   reductions    redundant    irredundant
c          MB     restarts        trail         variables
c           level     conflicts       glue           remaining
c 
c i 17.03 292 18 10 444 41936 8766  2% 12 2371896 77744 81%
c i 17.11 292 17 10 444 42960 9420  2% 12 2371896 77639 80%
c i 17.12 292 17 10 444 43123 9518  2% 12 2371896 77497 80%
c i 17.12 292 17 10 444 43150 9526  2% 12 2371896 77328 80%
c ] 17.12 292 17 10 444 43152 9526  2% 12 2371896 76807 80%
c 0 17.16 292 17 10 444 43152 9526  2% 12 2371896 76807 80%
c 
c --- [ closing proof ] ------------------------------------------------------
c 
c DRAT proof file 'proof\Dic3.drat' closed
c DRAT 660554 added clauses 26.05%
c DRAT 1874678 deleted clauses 73.95%
c DRAT 24752024 bytes (23.61 MB)
c 
c --- [ result ] -------------------------------------------------------------
c 
s UNSATISFIABLE
c 
c --- [ run-time profiling ] -------------------------------------------------
c 
c process time taken by individual solving procedures
c (percentage relative to process time for solving)
c 
c         8.39   55.08% simplify
c         6.81   44.72% search
c         3.53   23.18% vivify
c         3.48   22.87% unstable
c         2.97   19.49% stable
c         1.91   12.51% parse
c         1.11    7.28% probe
c         0.98    6.46% ternary
c         0.84    5.54% elim
c         0.77    5.03% subsume
c         0.36    2.36% walk
c   =================================
c        15.23   88.80% solve
c 
c last line shows process time for solving
c (percentage relative to total process time)
c 
c --- [ statistics ] ---------------------------------------------------------
c 
c chronological:              3215         7.45 %  of conflicts
c conflicts:                 43152      2832.54    per second
c decisions:                 46179      3031.24    per second
c fixed:                      6023         6.24 %  of all variables
c learned:                   42653        98.84 %  per conflict
c learned_lits:            1143534       100.00 %  learned literals
c minimized:                     0         0.00 %  learned literals
c shrunken:                 428005        37.43 %  learned literals
c minishrunken:              71679         6.27 %  learned literals
c otfs:                        133         0.31 %  of conflict
c propagations:           19413918         1.27 M  per second
c reduced:                    8106        18.78 %  per conflict
c rephased:                      8      5394.00    interval
c restarts:                    444        97.19    interval
c stabilizing:                   3        51.33 %  of conflicts
c substituted:               13650        14.15 %  of all variables
c subsumed:                 135631         3.55 %  of all clauses
c strengthened:                144         0.00 %  of all clauses
c ternary:                       8         0.00 %  of resolved
c trail reuses:                  0         0.00 %  of incremental calls
c vivified:                   1285         0.03 %  of all clauses
c walked:                        1     43152.00    interval
c weakened:                  27300         2.00    average size
c 
c seconds are measured in process time for solving
c 
c --- [ resources ] ----------------------------------------------------------
c 
c total process time since initialization:        17.16    seconds
c total real time since initialization:          526.70    seconds
c maximum resident set size of process:          479.48    MB
c 
c --- [ shutting down ] ------------------------------------------------------
c 
c exit 20
