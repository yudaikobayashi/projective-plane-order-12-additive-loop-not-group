# control: sum over H-orbit reps of size*stars(rep) and size*planes(rep), with and without pruning
g=$1; m=$2; PD=$3
S=0; P=0; SP=0
while read rep sz fo; do
  a=$(./search.exe $m all_$g.txt add_$g.txt orb_$g.txt -1 count 0 /dev/null $rep 2>/dev/null | sed 's/.*stars_with_T0_allowed=\([0-9]*\).*/\1/')
  rm -f tmp.prog; b=$(./search.exe $m all_$g.txt add_$g.txt orb_$g.txt -1 plane $PD tmp.prog $rep 2>/dev/null | sed 's/.*planes=\([0-9]*\).*/\1/')
  S=$((S+sz*a)); P=$((P+sz*${b:-0}))
done < horb_$g.txt
echo "$g sum size*stars=$S (= (n-2)*stars) sum size*planes=$P (= (n-2)*planes)"
