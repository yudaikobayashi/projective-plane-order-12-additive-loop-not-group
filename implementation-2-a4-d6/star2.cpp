// Independent check: stars at O in Cayley table 3-nets, and |C(star)|.
// usage: star GROUP MODE [args]
//  MODE count                      : just transversal counts
//  MODE run r m thr dumpLimit sym  : enumerate stars, top-level branches i%m==r; thr>0 => prune partial stars with |C|<thr
//                                    sym=1 => orbit-representative top-level reduction
#include <bits/stdc++.h>
using namespace std;
typedef uint64_t u64;
int n; int mul[16][16]; int inv_[16];
struct M{u64 a[3];};
static inline int pc3and(const M&x,const M&y){return __builtin_popcountll(x.a[0]&y.a[0])+__builtin_popcountll(x.a[1]&y.a[1])+__builtin_popcountll(x.a[2]&y.a[2]);}
typedef array<unsigned char,12> P;
void fail(const char*s){fprintf(stderr,"FAIL %s\n",s);exit(1);}
void abelian(vector<int> mods){
  n=1;for(int m:mods)n*=m;
  auto dec=[&](int x){vector<int>v;for(int m:mods){v.push_back(x%m);x/=m;}return v;};
  for(int x=0;x<n;x++)for(int y=0;y<n;y++){auto a=dec(x),b=dec(y);int z=0,mulv=1;for(size_t i=0;i<mods.size();i++){z+=((a[i]+b[i])%mods[i])*mulv;mulv*=mods[i];}mul[x][y]=z;}
}
void dihedral(int m){ n=2*m; // (a,b)= r^a s^b
  for(int x=0;x<n;x++)for(int y=0;y<n;y++){int a=x%m,b=x/m,c=y%m,d=y/m;int e=((a+(b?-c:c))%m+m)%m;int f=(b+d)%2;mul[x][y]=e+m*f;}
}
void q8(){n=8;for(int x=0;x<8;x++)for(int y=0;y<8;y++){int i=x%4,j=x/4,k=y%4,l=y/4;int e=i+(j?-k:k);int f=j+l;if(f==2){f=0;e+=2;}e=((e%4)+4)%4;mul[x][y]=e+4*f;}}
void a4(){ n=12; vector<array<int,4>> els; array<int,4> p={0,1,2,3};
  do{int invs=0;for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)if(p[i]>p[j])invs++;if(invs%2==0)els.push_back(p);}while(next_permutation(p.begin(),p.end()));
  if(els.size()!=12)fail("a4");
  for(int x=0;x<12;x++)for(int y=0;y<12;y++){array<int,4> q;for(int i=0;i<4;i++)q[i]=els[x][els[y][i]];int z=find(els.begin(),els.end(),q)-els.begin();mul[x][y]=z;}
}
void checkgroup(){
  for(int x=0;x<n;x++){if(mul[0][x]!=x||mul[x][0]!=x)fail("identity");}
  for(int x=0;x<n;x++)for(int y=0;y<n;y++)for(int z=0;z<n;z++)if(mul[mul[x][y]][z]!=mul[x][mul[y][z]])fail("assoc");
  for(int x=0;x<n;x++){int f=-1;for(int y=0;y<n;y++)if(mul[x][y]==0)f=y;if(f<0||mul[f][x]!=0)fail("inv");inv_[x]=f;}
}
vector<P> trans;
P cur;
void enumT(int row,unsigned cm,unsigned sm){
  if(row==n){trans.push_back(cur);return;}
  for(int y=0;y<n;y++){if(cm>>y&1)continue;int s=mul[row][y];if(sm>>s&1)continue;cur[row]=y;enumT(row+1,cm|1u<<y,sm|1u<<s);}
}
M maskOf(const P&p){M m={{0,0,0}};for(int x=0;x<n;x++){int c=x*n+p[x];m.a[c>>6]|=1ull<<(c&63);}return m;}
int NL,NC,W,LW,depthMax,thr,dumpLimit,dumped=0; long long need;
vector<P> lineP,candP; vector<M> lineM,candM;
vector<u64> compat, disj, contains_;
vector<int> region; M regionM;
vector<vector<u64>> candSt, aliveSt; int chosen[16]; int validUpTo;
map<int,long long> hist; long long stars, prunedNodes, nodes, degPass, prunedDeg; int degLim=0;
FILE* dumpF=nullptr;
static inline int popc(const u64*a,int w){int s=0;for(int i=0;i<w;i++)s+=__builtin_popcountll(a[i]);return s;}
void leaf(int d){
  for(int k=validUpTo+1;k<=d;k++){const u64*c=&compat[(size_t)chosen[k-1]*W];u64*dst=candSt[k].data();const u64*src=candSt[k-1].data();for(int i=0;i<W;i++)dst[i]=src[i]&c[i];}
  validUpTo=d;
  int cnt=popc(candSt[d].data(),W);
  stars++;hist[cnt]++;
  bool pass=false;
  if(cnt>=need){ // cell-degree test: every cell != O needs n-2 lines through it (one of them is the star line if the cell is in the region)
    int deg[144];memset(deg,0,sizeof deg);
    for(int i=0;i<W;i++){u64 w=candSt[d][i];while(w){int b=__builtin_ctzll(w);w&=w-1;const P&p=candP[i*64+b];for(int x=0;x<n;x++)deg[x*n+p[x]]++;}}
    pass=true;for(int c=1;c<n*n&&pass;c++){int nd=n-2-((regionM.a[c>>6]>>(c&63))&1);if(deg[c]<nd)pass=false;}
    if(pass)degPass++;
  }
  if(pass&&dumped<dumpLimit&&dumpF){dumped++;
    fprintf(dumpF,"STAR %d\n",cnt);
    for(int k=0;k<d;k++){for(int x=0;x<n;x++)fprintf(dumpF,"%d ",lineP[chosen[k]][x]);fprintf(dumpF,"\n");}
    for(int i=0;i<NC;i++)if(candSt[d][i>>6]>>(i&63)&1){for(int x=0;x<n;x++)fprintf(dumpF,"%d ",candP[i][x]);fprintf(dumpF,"\n");}
    fprintf(dumpF,"END\n");fflush(dumpF);}
}
void rec(int d,M used){
  nodes++;
  if(d==depthMax){leaf(d);return;}
  const u64*al=aliveSt[d].data();
  int best=-1,bc=1<<30;
  for(int c:region){ if(used.a[c>>6]>>(c&63)&1)continue; const u64*ct=&contains_[(size_t)c*LW];int s=0;for(int i=0;i<LW;i++)s+=__builtin_popcountll(al[i]&ct[i]);if(s<bc){bc=s;best=c;if(s==0)return;} }
  const u64*ct=&contains_[(size_t)best*LW];
  for(int i=0;i<LW;i++){u64 w=al[i]&ct[i];while(w){int b=__builtin_ctzll(w);w&=w-1;int L=i*64+b;
    chosen[d]=L; if(validUpTo>d)validUpTo=d;
    if(thr>0){const u64*c=&compat[(size_t)L*W];u64*dst=candSt[d+1].data();const u64*src=candSt[d].data();int s=0;for(int k=0;k<W;k++){dst[k]=src[k]&c[k];s+=__builtin_popcountll(dst[k]);}
      if(s<thr){prunedNodes++;validUpTo=d;continue;} validUpTo=d+1;
      if(degLim>0&&s<=degLim){ // cell-degree pruning on the partial star (sound: C only shrinks when star lines are added)
        int deg[144];memset(deg,0,sizeof deg);
        for(int k=0;k<W;k++){u64 w=dst[k];while(w){int b=__builtin_ctzll(w);w&=w-1;const P&p=candP[k*64+b];for(int x=0;x<n;x++)deg[x*n+p[x]]++;}}
        bool pass=true;for(int c=1;c<n*n&&pass;c++){int nd=n-2-((regionM.a[c>>6]>>(c&63))&1);if(deg[c]<nd)pass=false;}
        if(!pass){prunedDeg++;validUpTo=d;continue;}
      }}
    const u64*dj=&disj[(size_t)L*LW];u64*na=aliveSt[d+1].data();for(int k=0;k<LW;k++)na[k]=al[k]&dj[k];
    M u2=used;for(int k=0;k<3;k++)u2.a[k]|=lineM[L].a[k];
    rec(d+1,u2);
    if(validUpTo>d)validUpTo=d;
  }}
}
int main(int argc,char**argv){
  string g=argv[1];string mode=argv[2];
  if(g=="A4")a4();else if(g=="D6")dihedral(6);else if(g=="D4")dihedral(4);else if(g=="Q8")q8();
  else if(g=="Z2xZ6")abelian({2,6});else if(g=="Z11")abelian({11});else if(g=="Z3xZ3")abelian({3,3});else if(g=="Z9")abelian({9});
  else if(g=="Z2xZ2xZ2")abelian({2,2,2});else if(g=="Z2xZ4")abelian({2,4});else if(g=="Z7")abelian({7});else if(g=="Z12")abelian({12});else if(g=="Z8")abelian({8});else if(g=="Z5")abelian({5});else fail("group");
  checkgroup();
  enumT(0,0,0);
  for(auto&p:trans){if(p[0]==0){lineP.push_back(p);}else candP.push_back(p);}
  NL=lineP.size();NC=candP.size();
  printf("group %s n=%d transversals %zu through_O %d not_through_O %d\n",g.c_str(),n,trans.size(),NL,NC);fflush(stdout);
  if(mode=="count")return 0;
  int r=atoi(argv[3]),m=atoi(argv[4]);thr=atoi(argv[5]);dumpLimit=atoi(argv[6]);int sym=argc>7?atoi(argv[7]):0; degLim=argc>8?atoi(argv[8]):0;
  need=(long long)(n-1)*(n-2);depthMax=n-2;
  for(auto&p:lineP)lineM.push_back(maskOf(p));for(auto&p:candP)candM.push_back(maskOf(p));
  regionM={{0,0,0}};
  for(int x=1;x<n;x++)for(int y=1;y<n;y++)if(mul[x][y]!=0){int c=x*n+y;region.push_back(c);regionM.a[c>>6]|=1ull<<(c&63);}
  if((long long)region.size()!=need)fail("region");
  W=(NC+63)/64;LW=(NL+63)/64;
  compat.assign((size_t)NL*W,0);disj.assign((size_t)NL*LW,0);contains_.assign((size_t)n*n*LW,0);
  for(int L=0;L<NL;L++){u64*c=&compat[(size_t)L*W];for(int i=0;i<NC;i++)if(pc3and(lineM[L],candM[i])<=1)c[i>>6]|=1ull<<(i&63);
    u64*d=&disj[(size_t)L*LW];for(int j=0;j<NL;j++)if(pc3and(lineM[L],lineM[j])==1)d[j>>6]|=1ull<<(j&63);
    for(int x=1;x<n;x++){int cc=x*n+lineP[L][x];contains_[(size_t)cc*LW+(L>>6)]|=1ull<<(L&63);}}
  candSt.assign(depthMax+1,vector<u64>(W,0));aliveSt.assign(depthMax+1,vector<u64>(LW,0));
  for(int i=0;i<NC;i++)candSt[0][i>>6]|=1ull<<(i&63);
  vector<u64> alive0(LW,0);for(int i=0;i<NL;i++)alive0[i>>6]|=1ull<<(i&63);
  // top-level cases: list of (forced line, alive set)
  vector<int> topLine; vector<vector<u64>> topAlive;
  if(!sym){
    int best=-1,bc=1<<30;for(int c:region){int s=popc(&contains_[(size_t)c*LW],LW);if(s<bc){bc=s;best=c;}}
    for(int L=0;L<NL;L++)if(contains_[(size_t)best*LW+(L>>6)]>>(L&63)&1){topLine.push_back(L);topAlive.push_back(alive0);}
  } else {
    // symmetry group fixing O: generated by automorphisms, (x,y)->(y^-1,x^-1), (x,y)->(xy,y^-1)
    vector<vector<int>> gens; // cell permutations
    {vector<int> a(n*n),b(n*n);for(int x=0;x<n;x++)for(int y=0;y<n;y++){a[x*n+y]=inv_[y]*n+inv_[x];b[x*n+y]=mul[x][y]*n+inv_[y];}gens.push_back(a);gens.push_back(b);}
    // automorphisms: brute force over images of a generating set (try all maps defined by backtracking)
    {vector<int> im(n,-1);vector<vector<int>> auts;
      // find small generating set greedily
      vector<int> gs;vector<char> in(n,0);in[0]=1;int sz=1;
      auto closure=[&](){bool ch=true;while(ch){ch=false;for(int x=0;x<n;x++)if(in[x])for(int y=0;y<n;y++)if(in[y]&&!in[mul[x][y]]){in[mul[x][y]]=1;sz++;ch=true;}}};
      for(int x=1;x<n&&sz<n;x++)if(!in[x]){gs.push_back(x);in[x]=1;sz++;closure();}
      int k=gs.size();vector<int> img(k);
      function<void(int)> go=[&](int i){ if(i==k){ // extend
          vector<int> f(n,-1);f[0]=0;bool ok=true;for(int j=0;j<k;j++)f[gs[j]]=img[j];
          bool ch=true;while(ch&&ok){ch=false;for(int x=0;x<n&&ok;x++)if(f[x]>=0)for(int y=0;y<n;y++)if(f[y]>=0){int z=mul[x][y],fz=mul[f[x]][f[y]];if(f[z]<0){f[z]=fz;ch=true;}else if(f[z]!=fz){ok=false;break;}}}
          if(!ok)return;vector<char> seen(n,0);for(int x=0;x<n;x++){if(f[x]<0||seen[f[x]])return;seen[f[x]]=1;}
          auts.push_back(f);return;}
        for(int v=1;v<n;v++){img[i]=v;go(i+1);} };
      go(0);
      printf("automorphisms %zu\n",auts.size());
      for(auto&f:auts){vector<int> a(n*n);for(int x=0;x<n;x++)for(int y=0;y<n;y++)a[x*n+y]=f[x]*n+f[y];gens.push_back(a);}
    }
    map<P,int> idx;for(int L=0;L<NL;L++)idx[lineP[L]]=L;
    vector<vector<int>> lperm;
    for(auto&gp:gens){vector<int> lp(NL);for(int L=0;L<NL;L++){P q;vector<char> seen(n,0);for(int x=0;x<n;x++){int c=gp[x*n+lineP[L][x]];int xx=c/n;if(seen[xx])fail("sym not transversal");seen[xx]=1;q[xx]=c%n;}
        for(int x=n;x<12;x++)q[x]=lineP[L][x];
        auto it=idx.find(q);if(it==idx.end())fail("sym image not a line");lp[L]=it->second;}lperm.push_back(lp);}
    vector<int> orb(NL,-1);int no=0;vector<int> reps;vector<int> osz;
    for(int L=0;L<NL;L++)if(orb[L]<0){vector<int> st={L};orb[L]=no;int s=1;while(!st.empty()){int v=st.back();st.pop_back();for(auto&lp:lperm){int w=lp[v];if(orb[w]<0){orb[w]=no;s++;st.push_back(w);}}}reps.push_back(L);osz.push_back(s);no++;}
    printf("line orbits %d\n",no);
    // case i: star contains rep of orbit i and no line of orbits < i. Valid since |C| is invariant under the symmetry group
    // and any star can be moved so that a line of its minimal-index orbit becomes that orbit's representative.
    vector<u64> al=alive0;
    for(int i=0;i<no;i++){topLine.push_back(reps[i]);topAlive.push_back(al);for(int L=0;L<NL;L++)if(orb[L]==i)al[L>>6]&=~(1ull<<(L&63));}
  }
  int B=topLine.size();
  char fn[200];sprintf(fn,"prog_%s_thr%d_sym%d%s_%dof%d.txt",g.c_str(),thr,sym,degLim?"_deg":"",r,m);
  set<int> done;{FILE*f=fopen(fn,"r");if(f){char buf[100000];while(fgets(buf,sizeof buf,f)){int i;if(sscanf(buf,"branch %d",&i)==1&&strstr(buf," END"))done.insert(i);}fclose(f);}}
  FILE*pf=fopen(fn,"a");
  if(dumpLimit>0){char dn[200];sprintf(dn,"dump_%s_%dof%d.txt",g.c_str(),r,m);dumpF=fopen(dn,"a");}
  printf("top branches %d (this part: i%%%d==%d), W=%d LW=%d need=%lld thr=%d\n",B,m,r,W,LW,need,thr);fflush(stdout);
  for(int i=0;i<B;i++){ if(i%m!=r||done.count(i))continue;
    clock_t t0=clock();
    hist.clear();stars=0;prunedNodes=0;nodes=0;degPass=0;prunedDeg=0;
    int L=topLine[i];chosen[0]=L;validUpTo=0;
    bool ok=true;
    {const u64*c=&compat[(size_t)L*W];int s=0;for(int k=0;k<W;k++){candSt[1][k]=candSt[0][k]&c[k];s+=__builtin_popcountll(candSt[1][k]);}validUpTo=1;if(thr>0&&s<thr){ok=false;prunedNodes++;}}
    if(ok){const u64*dj=&disj[(size_t)L*LW];for(int k=0;k<LW;k++)aliveSt[1][k]=topAlive[i][k]&dj[k];
      M u={{0,0,0}};for(int k=0;k<3;k++)u.a[k]=lineM[L].a[k]&regionM.a[k];
      rec(1,u);}
    fprintf(pf,"branch %d stars %lld nodes %lld pruned %lld sec %.1f degpass %lld pruneddeg %lld hist",i,stars,nodes,prunedNodes,(double)(clock()-t0)/CLOCKS_PER_SEC,degPass,prunedDeg);
    for(auto&kv:hist)fprintf(pf," %d:%lld",kv.first,kv.second);fprintf(pf," END\n");fflush(pf);
  }
  fclose(pf);printf("part done\n");
  return 0;
}
