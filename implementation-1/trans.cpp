// dump all transversals of a Latin square: line = theta(0..n-1)
#include <bits/stdc++.h>
int n,M[20][20],th[20];bool uy[20],us[20];FILE*fo;long long c=0;
void go(int x){ if(x==n){c++;for(int i=0;i<n;i++)fprintf(fo,"%d ",th[i]);fprintf(fo,"\n");return;} for(int y=0;y<n;y++){int s=M[x][y];if(uy[y]||us[s])continue;uy[y]=us[s]=1;th[x]=y;go(x+1);uy[y]=us[s]=0;} }
int main(int a,char**v){FILE*f=fopen(v[1],"r");fscanf(f,"%d",&n);for(int i=0;i<n;i++)for(int j=0;j<n;j++)fscanf(f,"%d",&M[i][j]);fo=fopen(v[2],"w");go(0);fclose(fo);printf("%lld\n",c);}
