// Case search: planes whose non-net lines all lie in orbits >= k and which contain T0 (rep of orbit k through O).
// search.exe n allfile addfile orbfile k mode(count|plane) prunedepth progfile [T0index]
//  count: stars at O containing T0 (allowed: all transversals if k<0 meaning no orbit restriction)
//  plane: enumerate stars with pruning and extend each; writes progress per first-branch row (resumable)
#include "common.h"
#include "dlx.h"
#include <time.h>
int orb[MAXT],K,PD,mode; int cellcol[256]; uint64_t notcol[144][3]; static int pid[256][256];
int *cand[20]; int ncand[20]; int star[16]; int nl;
long long nstars,nplanes,nodes,pruned[20],nodesd[20];
static inline void setb(uint64_t*m,int c){m[c>>6]|=1ULL<<(c&63);}
static inline int getb(const uint64_t*m,int c){return (m[c>>6]>>(c&63))&1;}
long long extend(int*cl,int nc){ // DLX over pairs
 static char inStar[144][144]; memset(inStar,0,sizeof inStar);
 for(int i=0;i<n-2;i++){int cells[16];for(int x=0;x<n;x++)cells[x]=x*n+sig[star[i]][x];for(int a=0;a<n;a++)for(int b=0;b<n;b++)inStar[cells[a]][cells[b]]=1;}
 int npc=0;for(int a=0;a<n*n;a++)for(int b=a+1;b<n*n;b++){pid[a][b]=(!getb(notcol[a],b)||inStar[a][b])?0:++npc;}
 DLX d;dlx_init(&d,npc,npc+1+nc*n*(n-1)/2+10);
 for(int k=0;k<nc;k++){int t=cl[k],cols[200],m=0,cells[16];for(int x=0;x<n;x++)cells[x]=x*n+sig[t][x];
  for(int a=0;a<n;a++)for(int b=a+1;b<n;b++){int p=cells[a]<cells[b]?pid[cells[a]][cells[b]]:pid[cells[b]][cells[a]];if(!p){fprintf(stderr,"pair err\n");exit(1);}cols[m++]=p;}
  dlx_row(&d,t,cols,m);}
 DLXRun r;memset(&r,0,sizeof r);dlx_search(&d,&r);dlx_free(&d);return r.sols;}
// filter cand[dep-1] by new line star[dep-1] -> cand[dep]; then coverage check; return 1 if ok
int filter_check(int dep,int check){int*src=cand[dep-1],*dst=cand[dep],m=0;const uint64_t*lm=tm[star[dep-1]];
 for(int i=0;i<ncand[dep-1];i++){int t=src[i];if(pc3(tm[t],lm)<=1)dst[m++]=t;}ncand[dep]=m;
 if(!check)return 1;
 static uint64_t acc[144][3];memset(acc,0,sizeof acc);
 for(int i=0;i<m;i++){int t=dst[i];for(int x=0;x<n;x++){int c=x*n+sig[t][x];acc[c][0]|=tm[t][0];acc[c][1]|=tm[t][1];acc[c][2]|=tm[t][2];}}
 for(int l=0;l<dep;l++){int s=star[l];for(int x=1;x<n;x++){int p=x*n+sig[s][x];for(int w=0;w<3;w++){uint64_t need=notcol[p][w]&~tm[s][w];if(need&~acc[p][w])return 0;}}}
 return 1;}
unsigned char nax[MAXT][9]; unsigned short lab[144];
// leaf: compute candidates (allowed, not through O, <=1 cell on each star line) into cand[1]; coverage check
int T0g; int *pl_t[16]; unsigned char *pl_c[16]; int pl_n[16]; long long quickfail;
int leaf(){ for(int c=0;c<n*n;c++)lab[c]=0; for(int l=0;l<n-2;l++)for(int x=1;x<n;x++)lab[x*n+sig[star[l]][x]]=1u<<l;
 // quick necessary test: for each cell p of T0 (p != O), candidates through p must cover all required q
 for(int x=1;x<n;x++){int p=x*n+sig[T0g][x];uint64_t a0=0,a1=0,a2=0;const unsigned char*a=pl_c[x];
  for(int i=0;i<pl_n[x];i++,a+=n-3){unsigned seen=0;int ok=1;for(int k=0;k<n-3;k++){unsigned b=lab[a[k]];if(seen&b){ok=0;break;}seen|=b;}
   if(ok){int t=pl_t[x][i];a0|=tm[t][0];a1|=tm[t][1];a2|=tm[t][2];}}
  if((notcol[p][0]&~tm[T0g][0]&~a0)|(notcol[p][1]&~tm[T0g][1]&~a1)|(notcol[p][2]&~tm[T0g][2]&~a2)){quickfail++;return 0;}}
 int m=0,*dst=cand[1]; for(int i=0;i<ncand[0];i++){const unsigned char*a=nax[i];unsigned seen=0;int ok=1;for(int k=0;k<n-3;k++){unsigned b=lab[a[k]];if(seen&b){ok=0;break;}seen|=b;}if(ok)dst[m++]=cand[0][i];}
 ncand[1]=m; static uint64_t acc[144][3];memset(acc,0,sizeof acc);
 for(int i=0;i<m;i++){int t=dst[i];for(int x=0;x<n;x++){int c=x*n+sig[t][x];acc[c][0]|=tm[t][0];acc[c][1]|=tm[t][1];acc[c][2]|=tm[t][2];}}
 for(int l=0;l<n-2;l++){int s=star[l];for(int x=1;x<n;x++){int p=x*n+sig[s][x];for(int w=0;w<3;w++){uint64_t need=notcol[p][w]&~tm[s][w];if(need&~acc[p][w])return 0;}}}
 return 1;}
DLX d;
clock_t lastp;
void rec(int dep){nodes++;nodesd[dep]++;
 if((nodes&1023)==0&&clock()-lastp>10*CLOCKS_PER_SEC){lastp=clock();fprintf(stderr,"[%ld s]",(long)(clock()/CLOCKS_PER_SEC));for(int i=2;i<12;i++)fprintf(stderr," d%d:%lld/%lld",i,nodesd[i],pruned[i]);fprintf(stderr," stars=%lld\n",nstars);}
 if(d.R[0]==0){nstars++;if(mode==1){if(!leaf()){pruned[dep]++;return;}long long e=extend(cand[1],ncand[1]);if(e){nplanes+=e;FILE*f=fopen("FOUND.txt","a");fprintf(f,"K=%d planes=%lld star:",K,e);for(int i=0;i<dep;i++)fprintf(f," %d",star[i]);fprintf(f,"\n");fclose(f);}}return;}
 int cc=dlx_choose(&d);if(d.S[cc]==0)return;dlx_cover(&d,cc);
 for(int y=d.D[cc];y!=cc;y=d.D[y]){star[dep]=d.Row[y];for(int j=d.R[y];j!=y;j=d.R[j])dlx_cover(&d,d.C[j]);rec(dep+1);for(int j=d.L[y];j!=y;j=d.L[j])dlx_uncover(&d,d.C[j]);}
 dlx_uncover(&d,cc);}
int main(int argc,char**argv){n=atoi(argv[1]);load(argv[2],argv[3]);FILE*f=fopen(argv[4],"r");for(int t=0;t<NT;t++)fscanf(f,"%d",&orb[t]);fclose(f);
 K=atoi(argv[5]);mode=!strcmp(argv[6],"plane");PD=atoi(argv[7]);const char*pf=argv[8];
 int T0=-1;if(argc>9)T0=atoi(argv[9]);else for(int t=0;t<NT;t++)if(orb[t]==K&&sig[t][0]==0){T0=t;break;}
 if(T0<0||sig[T0][0]!=0||(K>=0&&orb[T0]!=K)){fprintf(stderr,"bad T0\n");return 1;}
 int allowed(int t){return K<0||orb[t]>=K;}
 for(int p=0;p<n*n;p++){memset(notcol[p],0,24);for(int q=0;q<n*n;q++){int xp=p/n,yp=p%n,xq=q/n,yq=q%n;if(xp!=xq&&yp!=yq&&add[xp][yp]!=add[xq][yq])setb(notcol[p],q);}}
 int nc=0;for(int x=1;x<n;x++)for(int y=1;y<n;y++)if(add[x][y]!=0)cellcol[x*n+y]=++nc;
 dlx_init(&d,nc,nc+1+NT*n);int nthr=0;
 for(int t=0;t<NT;t++)if(sig[t][0]==0&&allowed(t)){int cols[16],m=0;for(int x=1;x<n;x++)cols[m++]=cellcol[x*n+sig[t][x]];dlx_row(&d,t,cols,m);nthr++;}
 for(int i=0;i<20;i++)cand[i]=malloc(MAXT*4);ncand[0]=0;for(int t=0;t<NT;t++)if(sig[t][0]!=0&&allowed(t))cand[0][ncand[0]++]=t;
 for(int i=0;i<ncand[0];i++){int t=cand[0][i],k=0;for(int x=0;x<n;x++){int c=x*n+sig[t][x];if(x==0||sig[t][x]==0||add[x][sig[t][x]]==0)continue;nax[i][k++]=c;}if(k!=n-3){fprintf(stderr,"nax err\n");return 1;}}
 T0g=T0; for(int x=1;x<n;x++){int p=x*n+sig[T0][x];pl_t[x]=malloc(MAXT*4);pl_c[x]=malloc(MAXT*(n-3));pl_n[x]=0;
  for(int i=0;i<ncand[0];i++){int t=cand[0][i];if(sig[t][x]==sig[T0][x]){memcpy(pl_c[x]+pl_n[x]*(n-3),nax[i],n-3);pl_t[x][pl_n[x]++]=t;}}}
 // place T0: find its row in DLX and cover
 int x0=-1;for(int c=1;c<=nc&&x0<0;c++)for(int y=d.D[c];y!=c;y=d.D[y])if(d.Row[y]==T0){x0=y;break;}
 int c0=d.C[x0];dlx_cover(&d,c0);for(int j=d.R[x0];j!=x0;j=d.R[j])dlx_cover(&d,d.C[j]);star[0]=T0;
 fprintf(stderr,"K=%d T0=%d allowed thru-O=%d cand0=%d cand0=%d\n",K,T0,nthr,ncand[0],ncand[0]);
 clock_t t0=clock();
 // split at depth 1 for resumability
 static char done[MAXT];FILE*pg=fopen(pf,"r");long long S1=0,P1=0;int nd=0;
 if(pg){int k;long long a,b,c;double t;while(fscanf(pg,"%d %lld %lld %lld %lf",&k,&a,&b,&c,&t)==5){done[k]=1;S1+=a;P1+=b;nd++;}fclose(pg);}
 if(d.R[0]==0){printf("degenerate\n");return 0;}
 int cc=dlx_choose(&d);dlx_cover(&d,cc);
 for(int y=d.D[cc];y!=cc;y=d.D[y]){if(done[d.Row[y]])continue;clock_t ta=clock();nstars=nplanes=0;nodes=0;star[1]=d.Row[y];
  for(int j=d.R[y];j!=y;j=d.R[j])dlx_cover(&d,d.C[j]);rec(2);for(int j=d.L[y];j!=y;j=d.L[j])dlx_uncover(&d,d.C[j]);
  pg=fopen(pf,"a");fprintf(pg,"%d %lld %lld %lld %.2f\n",d.Row[y],nstars,nplanes,nodes,(double)(clock()-ta)/CLOCKS_PER_SEC);fclose(pg);S1+=nstars;P1+=nplanes;}
 dlx_uncover(&d,cc);
 printf("K=%d T0=%d stars_with_T0_allowed=%lld planes=%lld quickfail=%lld time=%.1fs\n",K,T0,S1,P1,quickfail,(double)(clock()-t0)/CLOCKS_PER_SEC);
 for(int i=2;i<12;i++)if(nodesd[i])fprintf(stderr," depth%d nodes=%lld pruned=%lld\n",i,nodesd[i],pruned[i]);
 return 0;}
