// all transversals of abelian group table, output each as sigma (row x -> col)
#include <stdio.h>
#include <stdlib.h>
int n,nf,mod[8],add[64][64],sig[64],uc[64],us[64];long long tot;FILE*fo;
void dfs(int r){if(r==n){tot++;for(int i=0;i<n;i++)fprintf(fo,"%d ",sig[i]);fprintf(fo,"\n");return;}
 for(int c=0;c<n;c++)if(!uc[c]){int s=add[r][c];if(us[s])continue;uc[c]=us[s]=1;sig[r]=c;dfs(r+1);uc[c]=us[s]=0;}}
int main(int argc,char**argv){nf=argc-2;n=1;for(int i=0;i<nf;i++){mod[i]=atoi(argv[i+1]);n*=mod[i];}
 for(int x=0;x<n;x++)for(int y=0;y<n;y++){int a=x,b=y,c=0,m=1;for(int i=nf-1;i>=0;i--){c+=((a%mod[i]+b%mod[i])%mod[i])*m;m*=mod[i];a/=mod[i];b/=mod[i];}add[x][y]=c;}
 fo=fopen(argv[argc-1],"w");dfs(0);fclose(fo);printf("%lld\n",tot);
 FILE*g=fopen("addtab.tmp","w");for(int x=0;x<n;x++){for(int y=0;y<n;y++)fprintf(g,"%d ",add[x][y]);fprintf(g,"\n");}fclose(g);}
