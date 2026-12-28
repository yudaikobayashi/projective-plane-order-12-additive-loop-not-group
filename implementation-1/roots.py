import numpy as np,sys
r=np.load(f'orb/{sys.argv[1]}.npy'); np.savetxt(f'orb/{sys.argv[1]}.txt',r,fmt='%d')
