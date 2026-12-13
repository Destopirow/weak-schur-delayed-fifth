void stats(int m){
 cerr<<m<<" cores "<<max_s<<" "<<max_frames<<" "<<paircount;
 for(int i=Q;i<=10;i++){
  cerr<<" | "<<i<<" "<<hits[i]<<" "<<stars[i]<<" "<<tried[i]<<" "<<calls[i]<<" "<<passed[i]<<":";
  for(int j=1;j<=10;j++)if(ranked[i][j])cerr<<j<<"="<<ranked[i][j]<<",";
 }
 cerr<<" t="<<clock()/(double)CLOCKS_PER_SEC<<endl;
}
int main(int argc,char**argv){
 Q=atoi(argv[1]);if(argc>2)stop=atoi(argv[2]);prepare();int m=0;string s;
 while(cin>>s){
  assert((int)s.size()==Q*(Q-1)/2);Graph g;Lin l;g.n=Q;int k=0;
  for(int i=0;i<Q;i++){
   if(i)l.fresh(i);else l.x[0]={};
   g.order[i]=i;
   for(int j=i+1;j<Q;j++){
    int c=s[k++]-'0';assert(c==0||c==1);g.e[i][j]=g.e[j][i]=c;g.deg[i][c]++;
   }
  }
  if(g.eq(l,2))solve(g,l);
  if(++m%10==0)stats(m);
 }
 stats(m);
}
