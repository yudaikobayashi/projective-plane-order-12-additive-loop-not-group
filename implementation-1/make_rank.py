# make_rank.py NAME : orb/NAME.txt (orbit root of every transversal) -> orb/NAME_rank.txt (orbit number of every
# transversal, orbits numbered by decreasing size, ties by smaller root). Input of plane2 / plane3.
import sys, collections
name = sys.argv[1]
r = [int(x) for x in open(f'orb/{name}.txt').read().split()]
c = collections.Counter(r)
num = {root: i for i, root in enumerate(sorted(c, key=lambda x: (-c[x], x)))}
open(f'orb/{name}_rank.txt', 'w').write(''.join(f'{num[x]}\n' for x in r))
print(name, 'orbits', len(c), 'sizes', sorted(c.values(), reverse=True))
