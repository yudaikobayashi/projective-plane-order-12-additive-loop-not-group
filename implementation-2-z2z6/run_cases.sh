# worker: run cases k = start, start+step, ... < 52 ; resumable
start=$1; step=$2
for ((k=start;k<52;k+=step)); do
  [ -f cases/k$k.done ] && continue
  nice -n 19 ./search.exe 12 all_2x6.txt add_2x6.txt orb_2x6.txt $k plane 0 cases/k$k.prog > cases/k$k.out 2> cases/k$k.err && mv cases/k$k.out cases/k$k.done
done
