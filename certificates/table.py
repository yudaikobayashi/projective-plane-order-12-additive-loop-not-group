"""Write the Cayley table of GROUP (gen.py's numbering) as n rows of n integers.
usage: python table.py GROUP OUT.txt      (input of stars2 / stars_dlx / covertree2)"""
import sys
from gen import GROUPS
T = GROUPS[sys.argv[1]]()
open(sys.argv[2], 'w').write(''.join(' '.join(map(str, r)) + '\n' for r in T))
