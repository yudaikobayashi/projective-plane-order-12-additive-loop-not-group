// Affine planes containing the group 3-net: exact cover of non-net-collinear cell pairs by transversals.
// usage: plane.exe n allfile addtab mode ...
//   mode count progfile lo hi [solfile]   : split on first column (pair choice by min S), resumable
//   mode est samples seed                 : Knuth estimator of tree size
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#define MAXR 200000
int n,R; unsigned char sig[MAXR][16]; int add[16][16];
#define MAXN 14000000
int *L,*Rr,*U,*D,*C,*RowOf; int S[20000],nn; long long cnt,nodes; int sol[200],depth; FILE*fo;
void cover(int c){Rr[L[c]]=Rr[c];L[Rr[c]]=L[c];for(int i=D[c];i!=c;i=D[i])for(int j=Rr[i];j!=i;j=Rr[j]){U[D[j]]=U[j];D[U[j]]=D[j];S[C[j]]--;}}
void uncover(int c){for(int i=U[c];i!=c;i=U[i])for(int j=L[i];j!=i;j=L[j]){S[C[j]]++;U[D[j]]=j;D[U[j]]=j;}Rr[L[c]]=c;L[Rr[c]]=c;}
int choose(){int c=Rr[0],best=c;for(;c;c=Rr[c]){if(S[c]<S[best]){best=c;if(S[c]<=1)break;}}return best;}
void search(){nodes++;if(Rr[0]==0){cnt++;if(fo){for(int i=0;i<depth;i++)fprintf(fo,"%d ",sol[i]);fprintf(fo,"\n");fflush(fo);}return;}
 int c=choose();if(S[c]==0)return;cover(c);
 for(int r=D[c];r!=c;r=D[r]){sol[depth++]=RowOf[r];for(int j=Rr[r];j!=r;j=Rr[j])cover(C[j]);search();for(int j=L[r];j!=r;j=L[j])uncover(C[j]);depth--;}uncover(c);}
int pid[256][256];
int main(int argc,char**argv){n=atoi(argv[1]);
 L=malloc(MAXN*4);Rr=malloc(MAXN*4);U=malloc(MAXN*4);D=malloc(MAXN*4);C=malloc(MAXN*4);RowOf=malloc(MAXN*4);
 FILE*f=fopen(argv[2],"r");R=0;int v;while(fscanf(f,"%d",&v)==1){sig[R][0]=v;for(int i=1;i<n;i++){fscanf(f,"%d",&v);sig[R][i]=v;}R++;}fclose(f);
 f=fopen(argv[3],"r");for(int x=0;x<n;x++)for(int y=0;y<n;y++)fscanf(f,"%d",&add[x][y]);fclose(f);
 // columns: pairs of cells not on common row/col/symbol line
 int nc=0;for(int a=0;a<n*n;a++)for(int b=a+1;b<n*n;b++){int xa=a/n,ya=a%n,xb=b/n,yb=b%n;
   if(xa==xb||ya==yb||add[xa][ya]==add[xb][yb])pid[a][b]=0;else pid[a][b]=++nc;}
 // sanity: every transversal is a transversal
 for(int r=0;r<R;r++){int us[16]={0},uc[16]={0};for(int x=0;x<n;x++){if(uc[sig[r][x]]++||us[add[x][sig[r][x]]]++){printf("bad transversal %d\n",r);return 1;}}}
 for(int c=0;c<=nc;c++){L[c]=c-1;Rr[c]=c+1;U[c]=D[c]=c;C[c]=c;S[c]=0;}L[0]=nc;Rr[nc]=0;nn=nc+1;
 for(int r=0;r<R;r++){int first=-1;int cell[16];for(int x=0;x<n;x++)cell[x]=x*n+sig[r][x];
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){int c=pid[cell[i]][cell[j]];if(!c){printf("err\n");return 1;}int k=nn++;C[k]=c;RowOf[k]=r;U[k]=U[c];D[k]=c;D[U[c]]=k;U[c]=k;S[c]++;
   if(first<0){first=k;L[k]=Rr[k]=k;}else{L[k]=L[first];Rr[k]=first;Rr[L[first]]=k;L[first]=k;}}}
 fprintf(stderr,"rows=%d cols=%d nodes=%d\n",R,nc,nn);
 if(!strcmp(argv[4],"count")){int lo=atoi(argv[6]),hi=atoi(argv[7]);fo=argc>8?fopen(argv[8],"a"):NULL;
  static char done[MAXR];FILE*pg=fopen(argv[5],"r");if(pg){int k;long long w,z;double t;while(fscanf(pg,"%d %lld %lld %lf",&k,&w,&z,&t)==4)done[k]=1;fclose(pg);}
  // first column: pair (O, P) -- fixed choice: column with min S among pairs containing cell 0
  int c=0;for(int b=1;b<n*n;b++){int q=pid[0][b];if(q&&(c==0||S[q]<S[c]))c=q;}  // pair (O,P), min S
  fprintf(stderr,"first col %d size %d\n",c,S[c]);
  cover(c);int idx=0;
  for(int r=D[c];r!=c;r=D[r],idx++){if(idx<lo||idx>=hi||done[RowOf[r]])continue;clock_t t0=clock();cnt=0;nodes=0;depth=0;sol[depth++]=RowOf[r];
   for(int j=Rr[r];j!=r;j=Rr[j])cover(C[j]);search();for(int j=L[r];j!=r;j=L[j])uncover(C[j]);
   pg=fopen(argv[5],"a");fprintf(pg,"%d %lld %lld %.2f\n",RowOf[r],cnt,nodes,(double)(clock()-t0)/CLOCKS_PER_SEC);fclose(pg);}
  uncover(c);
 } else { // estimator
  int samples=atoi(argv[5]);srand(atoi(argv[6]));double sumN=0,sumS=0;int stk[200];
  for(int s=0;s<samples;s++){double w=1,N=0;int d=0;int cols[200],rows[200];
   while(1){N+=w;if(Rr[0]==0){sumS+=w;break;}int c=choose();if(S[c]==0)break;int k=rand()%S[c];int r=D[c];while(k--)r=D[r];
    w*=S[c];cover(c);for(int j=Rr[r];j!=r;j=Rr[j])cover(C[j]);cols[d]=c;rows[d]=r;d++;}
   while(d>0){d--;int r=rows[d];for(int j=L[r];j!=r;j=L[j])uncover(C[j]);uncover(cols[d]);}
   sumN+=N; if((s+1)%(samples/10>0?samples/10:1)==0)fprintf(stderr,"%d est nodes=%.3e sols=%.3e\n",s+1,sumN/(s+1),sumS/(s+1));}
  printf("est nodes=%.4e est solutions=%.4e\n",sumN/samples,sumS/samples);}
 return 0;}
