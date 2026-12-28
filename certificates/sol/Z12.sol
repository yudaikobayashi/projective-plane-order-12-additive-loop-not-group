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
c opening file to write 'proof\Z12.drat'
c writing binary proof trace to 'proof\Z12.drat'
c 
c --- [ parsing input ] ------------------------------------------------------
c 
c reading DIMACS file from 'cnf\Z12.cnf'
c opening file to read 'cnf\Z12.cnf'
c found 'p cnf 96480 3601570' header
c parsed 3601570 clauses in 2.06 seconds process time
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
c *  2.06 478  0 0   0    0    0  0% 0 3601440 91480 95%
c {  2.06 479  0 0   0    0    0  0% 0 3601440 91480 95%
c -  2.88 343 18 1  10  301  131  6% 5 2525221 91480 95%
c }  2.91 344 15 1  54 1000  423  6% 5 2525221 91480 95%
c [  2.92 344  0 1  54 1000  423  0% 0 2525221 91480 95%
c O  2.92 344 29 1  54 1002  425 11% 5 2525221 91480 95%
c -  3.52 246 22 2  54 1742 1013  8% 10 2525221 91480 95%
c ]  3.56 247 18 2  55 3000 2033  7% 10 2525221 91480 95%
c {  3.56 247 15 2  55 3000 2033  6% 5 2525221 91480 95%
c F  3.56 247 15 2  55 3004 2036  6% 5 2525221 91480 95%
c -  3.81 247 11 3 110 3905 1971  6% 5 2525221 91480 95%
c d  4.06 250  9 3 166 5000 2524  6% 5 2497921 77830 81%
c 2  4.72 264  9 3 166 5000 2569  6% 5 2377501 77830 81%
c p  5.11 272  9 3 166 5000 2569  6% 5 2377501 77830 81%
c i  5.66 260  9 3 196 5462 2822  1% 5 2377501 77829 81%
c #  5.67 272  8 3 236 6009 3071  1% 5 2377501 77829 81%
c -  5.97 248  8 4 276 6787 1271  1% 5 2377277 77829 81%
c }  5.98 251  8 4 290 7000 1403  1% 5 2377277 77829 81%
c [  5.98 251 18 4 290 7000 1403  9% 10 2377277 77829 81%
c i  6.08 266 14 4 291 8255 2259  6% 9 2377277 77828 81%
c 
c  seconds   reductions   redundant   irredundant
c          MB    restarts        trail        variables
c           level    conflicts       glue          remaining
c 
c I  6.12 281 14 4 292 10010 3524  4% 9 2377277 77828 81%
c -  6.38 258 15 5 293 10351 2477  4% 10 2377051 77828 81%
c s  6.59 143 16 5 293 10598 2654  4% 10 2377051 77828 81%
c v  8.30 270 16 5 293 10598 2654  4% 10 2376587 77828 81%
c w  8.39 270 16 5 293 10598 2629  4% 10 2376587 77828 81%
c t  8.42 270 16 5 293 10598 2628  4% 10 2376587 77828 81%
c ^  9.19 267 16 5 293 10598 2628  4% 10 2376587 77828 81%
c -  9.61 272 17 6 295 14629 4604  3% 12 2376587 77828 81%
c ]  9.62 273 17 6 295 15004 4891  3% 12 2376587 77828 81%
c {  9.62 273  8 6 295 15004 4891  1% 5 2376587 77828 81%
c 2  9.95 268  8 6 296 15004 4887  1% 5 2376587 77828 81%
c p 10.27 270  8 6 296 15004 4909  1% 5 2376587 77828 81%
c B 10.41 265  8 6 297 15011 4916  1% 5 2376587 77828 81%
c i 10.52 269  7 6 392 17278 5927  1% 5 2376587 77827 81%
c i 10.56 270  7 6 440 18752 6633  1% 5 2376587 77826 81%
c - 10.80 270  7 7 466 19619 2418  1% 5 2376141 77826 81%
c i 10.81 270  7 7 495 20022 2599  1% 5 2376141 77825 81%
c W 11.17 268  7 7 540 21012 2480  1% 5 2375919 77825 81%
c i 11.19 268  7 7 540 21316 2597  1% 5 2375919 77824 81%
c i 11.20 269  7 7 614 22764 3225  1% 5 2375919 77823 81%
c 
c  seconds   reductions   redundant   irredundant
c          MB    restarts        trail        variables
c           level    conflicts       glue          remaining
c 
c i 11.22 269  7 7 645 23769 3658  1% 5 2375919 77822 81%
c i 11.25 269  7 7 675 24859 4194  1% 5 2375919 77821 81%
c - 11.55 270  7 8 698 25321 1018  1% 5 2375041 77821 81%
c i 11.56 270  7 8 714 25894 1275  1% 5 2375041 77820 81%
c i 11.58 271  7 8 724 26624 1593  1% 5 2375041 77819 81%
c i 11.61 271  6 8 740 27553 2017  1% 5 2375041 77818 81%
c F 11.62 271  6 8 750 28016 2254  1% 5 2375041 77818 81%
c i 11.64 271  6 8 768 28688 2577  1% 5 2375041 77817 81%
c i 11.67 271  6 8 821 29369 2958  1% 5 2375041 77816 81%
c p 12.48 284  6 8 858 30006 3255  1% 5 2375041 77816 81%
c i 12.67 265  6 8 860 30137 3324  1% 5 2375041 77815 81%
c v 14.62 273  6 8 871 30328 3405  1% 5 2374272 77815 81%
c w 14.70 273  6 8 871 30328 3397  1% 5 2374272 77815 81%
c ^ 15.56 274  6 8 871 30328 3397  1% 5 2372987 77815 81%
c i 15.58 274  6 8 876 30657 3545  1% 5 2372987 77814 81%
c i 15.58 274  6 8 885 30896 3671  1% 5 2372987 77813 81%
c } 15.59 274  6 8 886 31004 3757  1% 5 2372987 77813 81%
c [ 15.59 274 17 8 886 31004 3757  3% 12 2372987 77813 81%
c - 15.94 282 17 9 886 31735 1387  3% 11 2372567 77813 81%
c i 16.00 288 16 9 887 34225 3254  2% 11 2372567 77812 81%
c 
c  seconds   reductions   redundant    irredundant
c          MB    restarts        trail         variables
c           level    conflicts       glue           remaining
c 
c B 16.08 289 17 9 889 36018 4582  2% 11 2372567 77812 81%
c - 16.44 290 17 10 891 38861 5780  2% 12 2372343 77812 81%
c i 16.55 290 16 10 892 41519 7531  2% 11 2372343 77749 81%
c i 16.59 290 16 10 893 42282 7980  2% 11 2372343 77639 80%
c i 16.59 290 16 10 893 42357 8006  2% 11 2372343 77489 80%
c i 16.59 290 16 10 893 42366 8010  2% 11 2372343 77337 80%
c ] 16.59 290 16 10 893 42371 8011  2% 11 2372343 77107 80%
c 0 16.62 290 16 10 893 42371 8011  2% 11 2372343 77107 80%
c 
c --- [ closing proof ] ------------------------------------------------------
c 
c DRAT proof file 'proof\Z12.drat' closed
c DRAT 658898 added clauses 26.01%
c DRAT 1874390 deleted clauses 73.99%
c DRAT 24367421 bytes (23.24 MB)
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
c         8.23   56.55% simplify
c         6.30   43.24% search
c         3.30   22.64% vivify
c         3.25   22.32% unstable
c         2.72   18.67% stable
c         2.06   14.16% parse
c         1.16    7.94% probe
c         0.97    6.65% subsume
c         0.91    6.22% ternary
c         0.77    5.26% elim
c         0.33    2.25% walk
c   =================================
c        14.56   87.59% solve
c 
c last line shows process time for solving
c (percentage relative to total process time)
c 
c --- [ statistics ] ---------------------------------------------------------
c 
c chronological:              3219         7.60 %  of conflicts
c conflicts:                 42371      2909.60    per second
c decisions:                 46057      3162.71    per second
c fixed:                      5723         5.93 %  of all variables
c learned:                   41823        98.71 %  per conflict
c learned_lits:            1048952       100.00 %  learned literals
c minimized:                     0         0.00 %  learned literals
c shrunken:                 426192        40.63 %  learned literals
c minishrunken:              63814         6.08 %  learned literals
c otfs:                        217         0.51 %  of conflict
c propagations:           18995995         1.30 M  per second
c reduced:                    7698        18.17 %  per conflict
c rephased:                      8      5296.38    interval
c restarts:                    893        47.45    interval
c stabilizing:                   3        50.43 %  of conflicts
c substituted:               13650        14.15 %  of all variables
c subsumed:                 137880         3.60 %  of all clauses
c strengthened:                239         0.01 %  of all clauses
c ternary:                      45         0.00 %  of resolved
c trail reuses:                  0         0.00 %  of incremental calls
c vivified:                   1275         0.03 %  of all clauses
c walked:                        1     42371.00    interval
c weakened:                  27300         2.00    average size
c 
c seconds are measured in process time for solving
c 
c --- [ resources ] ----------------------------------------------------------
c 
c total process time since initialization:        16.62    seconds
c total real time since initialization:          474.54    seconds
c maximum resident set size of process:          479.64    MB
c 
c --- [ shutting down ] ------------------------------------------------------
c 
c exit 20
