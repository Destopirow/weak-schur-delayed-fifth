// For a numerical terminal, a non-exceptional column either contains
// a monochromatic triangle on a dyad (old), or at least two distinct
// fresh monochromatic triangles. Tally duplicate z before any CSP.
#define main checkmain
#include "packetcheck.cc"
#undef main
int tick[LIM],multiplicity[LIM];
int main(int argc,char**argv){
 ios::sync_with_stdio(false);cin.tie(nullptr);
 assert(argc==2);
 ifstream f(argv[1]);int n;f>>n;assert(n==4||n==5);vector<int>L(n),t(n);for(int&x:L)f>>x;string w;f>>w;assert(f&&w.size()==45);
 K=n==4?14:18;
 int peak=0;long long geom=0,after=0,single=0;
 while(cin>>t[0]){
  for(int i=1;i<n;i++)cin>>t[i];
  if(n==4){int v;cin>>v;assert(v==4*t[3]);}
  assert(cin);peak=max(peak,*max_element(t.begin(),t.end()));
  cases++;
  if(!(cases%500000))cerr<<cases<<" "<<hits<<" "<<peak<<" "<<clock()/double(CLOCKS_PER_SEC)<<endl;
  if(!setup(L,w,t))continue;
  W U;int count=0,timer=2*cases;
  auto feasible=[](int x,int c){return x>0&&((fix[x]?fix[x]:7)&~block[x]&c);};
  for(int i=0;i<135;i++){
   auto [z,x,y,c]=listw[i];
   if(!feasible(z,6)||!feasible(abs(z-x),c)||!feasible(abs(z-y),c))continue;
   U.set(i);
   if(tick[z]!=timer)tick[z]=timer,multiplicity[z]=0;
   if(multiplicity[z]<2){multiplicity[z]+=1+(c==1);count+=multiplicity[z]>=2;}
  }
  if(count<K)continue;
  geom++;
  W B;count=0;
  for(int i=U._Find_first();i<135;i=U._Find_next(i)){
   auto [z,x,y,c]=listw[i];
   if(tick[z]==timer&&multiplicity[z]<2)continue;
   CSP m;single++;
   if(!m.viable(i))continue;
   B.set(i);
   if(tick[z]!=timer+1)tick[z]=timer+1,multiplicity[z]=0;
   if(multiplicity[z]<2){multiplicity[z]+=1+(c==1);count+=multiplicity[z]>=2;}
  }
  if(count<K)continue;
  after++;U.reset();
  for(int i=B._Find_first();i<135;i=B._Find_next(i))if(multiplicity[listw[i].z]>=2){U.set(i);graph[i].reset();}
  passing++;
  for(int i=U._Find_first();i<135;i=U._Find_next(i))
   for(int j=U._Find_next(i);j<135;j=U._Find_next(j)){
    links++;CSP m;
    if(m.viable(i,j)){graph[i].set(j);graph[j].set(i);}
   }
  if(reaches(U,K)){
   for(int x:t)cout<<x<<" ";cout<<endl;hits++;
  }
 }
 cerr<<"end "<<cases<<" "<<geom<<" "<<single<<" "<<after<<" "<<links<<" "<<hits<<" "<<peak<<" "<<clock()/double(CLOCKS_PER_SEC)<<endl;
}
