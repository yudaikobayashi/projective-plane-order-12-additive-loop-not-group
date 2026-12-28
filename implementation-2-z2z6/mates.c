// count decompositions of all n^2 cells into n disjoint transversals (orthogonal mates), split by line through O
// usage: mates.exe n allfile progressfile lo hi [outfile]
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#define MAXR 200000
int n,R; unsigned char sig[MAXR][16];
#define MAXN 3000000
int L[MAXN],Rr[MAXN],U[MAXN],D[MAXN],C[MAXN],RowOf[MAXN],S[300],nn; long long cnt; int sol[16],depth; FILE*fo;
void cover(int c){Rr[L[c]]=Rr[c];L[Rr[c]]=L[c];for(int i=D[c];i!=c;i=D[i])for(int j=Rr[i];j!=i;j=Rr[j]){U[D[j]]=U[j];D[U[j]]=D[j];S[C[j]]--;}}
void uncover(int c){for(int i=U[c];i!=c;i=U[i])for(int j=L[i];j!=i;j=L[j]){S[C[j]]++;U[D[j]]=j;D[U[j]]=j;}Rr[L[c]]=c;L[Rr[c]]=c;}
void search(){if(Rr[0]==0){cnt++;if(fo){for(int i=0;i<depth;i++)fprintf(fo,"%d ",sol[i]);fprintf(fo,"\n");}return;}
 int c=Rr[0],best=c;for(;c;c=Rr[c])if(S[c]<S[best])best=c;c=best;if(S[c]==0)return;cover(c);
 for(int r=D[c];r!=c;r=D[r]){sol[depth++]=RowOf[r];for(int j=Rr[r];j!=r;j=Rr[j])cover(C[j]);search();for(int j=L[r];j!=r;j=L[j])uncover(C[j]);depth--;}uncover(c);}
int main(int argc,char**argv){n=atoi(argv[1]);FILE*f=fopen(argv[2],"r");R=0;int v;
 while(fscanf(f,"%d",&v)==1){sig[R][0]=v;for(int i=1;i<n;i++){fscanf(f,"%d",&v);sig[R][i]=v;}R++;}fclose(f);
 int nc=n*n;for(int c=0;c<=nc;c++){L[c]=c-1;Rr[c]=c+1;U[c]=D[c]=c;C[c]=c;S[c]=0;}L[0]=nc;Rr[nc]=0;nn=nc+1;
 for(int r=0;r<R;r++){int first=-1;for(int x=0;x<n;x++){int c=1+x*n+sig[r][x];int k=nn++;C[k]=c;RowOf[k]=r;U[k]=U[c];D[k]=c;D[U[c]]=k;U[c]=k;S[c]++;if(first<0){first=k;L[k]=Rr[k]=k;}else{L[k]=L[first];Rr[k]=first;Rr[L[first]]=k;L[first]=k;}}}
 int lo=atoi(argv[4]),hi=atoi(argv[5]); fo=argc>6?fopen(argv[6],"a"):NULL;
 static char done[MAXR]; FILE*pg=fopen(argv[3],"r"); if(pg){int k;long long w;double t;while(fscanf(pg,"%d %lld %lf",&k,&w,&t)==3)done[k]=1;fclose(pg);}
 int c=1; cover(c); int idx=0;
 for(int r=D[c];r!=c;r=D[r],idx++){if(idx<lo||idx>=hi||done[RowOf[r]])continue;clock_t t0=clock();cnt=0;depth=0;sol[depth++]=RowOf[r];
  for(int j=Rr[r];j!=r;j=Rr[j])cover(C[j]);search();for(int j=L[r];j!=r;j=L[j])uncover(C[j]);
  pg=fopen(argv[3],"a");fprintf(pg,"%d %lld %.2f\n",RowOf[r],cnt,(double)(clock()-t0)/CLOCKS_PER_SEC);fclose(pg);if(fo)fflush(fo);}
 uncover(c);if(fo)fclose(fo);return 0;}
