// stars at O and their extensions to affine planes
// ext.exe n allfile addfile all progfile lo hi   : enumerate all stars (split on first star column), extend each
// ext.exe n allfile addfile est samples seed     : Knuth estimate of #stars, extend sampled stars
#include "common.h"
#include "dlx.h"
#include <time.h>
int thru[MAXT],NO; int cellcol[256]; static int pid[256][256]; int npc;
long long extnodes_tot; double exttime_tot;
long long extend(int*star,long long*nodes_out,int*ncand_out){
 // pairs not net-collinear and not inside a star line
 static char inStar[256][256]; memset(inStar,0,sizeof inStar);
 for(int i=0;i<n-2;i++){int cells[16];for(int x=0;x<n;x++)cells[x]=x*n+sig[star[i]][x];for(int a=0;a<n;a++)for(int b=0;b<n;b++)inStar[cells[a]][cells[b]]=1;}
 npc=0;for(int a=0;a<n*n;a++)for(int b=a+1;b<n*n;b++){int xa=a/n,ya=a%n,xb=b/n,yb=b%n;
   pid[a][b]=(xa==xb||ya==yb||add[xa][ya]==add[xb][yb]||inStar[a][b])?0:++npc;}
 static int cand[MAXT];int nc=0;
 for(int t=0;t<NT;t++){if(tm[t][0]&1)continue;int ok=1;for(int i=0;i<n-2&&ok;i++)if(pc3(tm[t],tm[star[i]])>1)ok=0;if(ok)cand[nc++]=t;}
 DLX d;dlx_init(&d,npc,npc+1+nc*n*(n-1)/2+10);
 for(int k=0;k<nc;k++){int t=cand[k],cols[200],m=0,cells[16];for(int x=0;x<n;x++)cells[x]=x*n+sig[t][x];
  for(int a=0;a<n;a++)for(int b=a+1;b<n;b++){int p=cells[a]<cells[b]?pid[cells[a]][cells[b]]:pid[cells[b]][cells[a]];if(!p){fprintf(stderr,"pair err\n");exit(1);}cols[m++]=p;}
  dlx_row(&d,t,cols,m);}
 DLXRun r;memset(&r,0,sizeof r);dlx_search(&d,&r);dlx_free(&d);*nodes_out=r.nodes;*ncand_out=nc;return r.sols;}
int main(int argc,char**argv){n=atoi(argv[1]);load(argv[2],argv[3]);
 NO=0;for(int t=0;t<NT;t++)if(sig[t][0]==0)thru[NO++]=t;
 int nc=0;memset(cellcol,0,sizeof cellcol);for(int x=1;x<n;x++)for(int y=1;y<n;y++)if(add[x][y]!=0)cellcol[x*n+y]=++nc;
 DLX d;dlx_init(&d,nc,nc+1+NO*n);
 for(int k=0;k<NO;k++){int cols[16],m=0;for(int x=1;x<n;x++){int c=cellcol[x*n+sig[thru[k]][x]];if(!c){fprintf(stderr,"cell err\n");return 1;}cols[m++]=c;}dlx_row(&d,k,cols,m);}
 fprintf(stderr,"NT=%d through O=%d starcells=%d\n",NT,NO,nc);
 if(!strcmp(argv[4],"all")){ // depth-first over stars, extend each
  const char*pf=argv[5];int lo=atoi(argv[6]),hi=atoi(argv[7]);static char done[MAXT];FILE*pg=fopen(pf,"r");
  if(pg){int k;long long a,b,c2;double t;while(fscanf(pg,"%d %lld %lld %lld %lf",&k,&a,&b,&c2,&t)==5)done[k]=1;fclose(pg);}
  int c=dlx_choose(&d);dlx_cover(&d,c);int idx=0;
  for(int x=d.D[c];x!=c;x=d.D[x],idx++){if(idx<lo||idx>=hi||done[d.Row[x]])continue;clock_t t0=clock();
   for(int j=d.R[x];j!=x;j=d.R[j])dlx_cover(&d,d.C[j]);
   // enumerate stars in this branch with explicit stack via recursion
   long long nst=0,next=0,nplanes=0; int st[16];st[0]=thru[d.Row[x]];
   void rec(int dep){ if(d.R[0]==0){nst++;long long nd;int ncand;long long e=extend(st,&nd,&ncand);if(e){next++;nplanes+=e;}return;}
     int cc=dlx_choose(&d);if(d.S[cc]==0)return;dlx_cover(&d,cc);
     for(int y=d.D[cc];y!=cc;y=d.D[y]){st[dep]=thru[d.Row[y]];for(int j=d.R[y];j!=y;j=d.R[j])dlx_cover(&d,d.C[j]);rec(dep+1);for(int j=d.L[y];j!=y;j=d.L[j])dlx_uncover(&d,d.C[j]);}
     dlx_uncover(&d,cc);}
   rec(1);
   for(int j=d.L[x];j!=x;j=d.L[j])dlx_uncover(&d,d.C[j]);
   pg=fopen(pf,"a");fprintf(pg,"%d %lld %lld %lld %.2f\n",d.Row[x],nst,next,nplanes,(double)(clock()-t0)/CLOCKS_PER_SEC);fclose(pg);}
 } else { int samples=atoi(argv[5]);srand(atoi(argv[6]));double sumS=0,sumN=0;long long gotstars=0,gotext=0;double et=0,en=0,ecand=0;
  for(int s=0;s<samples;s++){double w=1;int dd=0,cols[20],rows[20],st[16];
   while(1){sumN+=w;if(d.R[0]==0){sumS+=w;break;}int c=dlx_choose(&d);if(d.S[c]==0)break;int k=((rand()<<15)^rand())%d.S[c];int x=d.D[c];while(k--)x=d.D[x];
    w*=d.S[c];dlx_cover(&d,c);for(int j=d.R[x];j!=x;j=d.R[j])dlx_cover(&d,d.C[j]);cols[dd]=c;rows[dd]=x;st[dd]=thru[d.Row[x]];dd++;}
   if(d.R[0]==0){gotstars++;clock_t t0=clock();long long nd;int ncand;long long e=extend(st,&nd,&ncand);et+=(double)(clock()-t0)/CLOCKS_PER_SEC;en+=nd;ecand+=ncand;if(e)gotext++;}
   while(dd>0){dd--;int x=rows[dd];for(int j=d.L[x];j!=x;j=d.L[j])dlx_uncover(&d,d.C[j]);dlx_uncover(&d,cols[dd]);}
   if((s+1)%(samples/10>0?samples/10:1)==0)fprintf(stderr,"%d: est stars=%.4e (probes reaching star %lld, extendable %lld, avg ext nodes %.1f avg cand %.1f avg ext time %.4fs)\n",s+1,sumS/(s+1),gotstars,gotext,en/(gotstars?gotstars:1),ecand/(gotstars?gotstars:1),et/(gotstars?gotstars:1));}
  printf("est stars=%.4e  est star-tree nodes=%.4e\n",sumS/samples,sumN/samples);}
 return 0;}
