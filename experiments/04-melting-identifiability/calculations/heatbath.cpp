#include <cmath>
#include <array>
#include <vector>
#include <random>
#include <iostream>
#include <fstream>
#include <iomanip>
#include <stdexcept>
#include <string>
#include <complex>
#include <algorithm>
#include <ctime>
using V=std::array<double,3>; using X=std::vector<V>;
constexpr double pi=3.14159265358979323846; constexpr int N=108;
double bump(double r2){if(r2<=1.45*1.45 || r2>=1.70*1.70)return 0.; double u=(std::sqrt(r2)-1.575)/.125; return std::exp(1.-1./(1.-u*u));}
double dist(const V&a,const V&b,double L){double s=0.; for(int k=0;k<3;++k){double t=a[k]-b[k]; if(t>L*.5)t-=L; else if(t<-.5*L)t+=L; s+=t*t;}return s;}
double energy(const X&x,double L){double W=0;for(int i=0;i<N;++i)for(int j=0;j<i;++j){double r=dist(x[i],x[j],L);if(r<1)return -1.;W+=bump(r);}return W;}
double local(const X&x,double L,int i,const V&pt){double W=0;for(int j=0;j<N;++j)if(j!=i){double r=dist(pt,x[j],L);if(r<1)return -1.;W+=bump(r);}return W;}
double order(const X&x,double L){double o=0;for(int k=0;k<3;++k){double a=0,b=0;for(auto &pt:x){double t=12*pi*pt[k]/L;a+=cos(t);b+=sin(t);}o+=(a*a+b*b)/(N*N);}return o/3;}
struct State{X x; double L;};
State fcc(double rho){State s; s.L=std::cbrt(N/rho);std::array<V,4> base={V{0,0,0},V{0,.5,.5},V{.5,0,.5},V{.5,.5,0}};for(int i=0;i<3;i++)for(int j=0;j<3;j++)for(int k=0;k<3;k++)for(auto &b:base)s.x.push_back(V{(i+b[0])*s.L/3,(j+b[1])*s.L/3,(k+b[2])*s.L/3});return s;}

// Fixed cutoff global Q6, normalized over undirected bonds; l=6 even.
double q6(const X&x,double L){std::complex<double> c[7]={};int nb=0;for(int i=0;i<N;i++)for(int j=0;j<i;j++){V d;double r=0;for(int k=0;k<3;k++){double t=x[i][k]-x[j][k];d[k]=t-(t>L*.5?L:(t<-.5*L?-L:0.));r+=d[k]*d[k];}if(r>=1.4*1.4)continue;nb++;double z=d[2]/sqrt(r),phi=atan2(d[1],d[0]);for(int m=0;m<=6;m++)c[m]+=std::assoc_legendre(6,m,z)*std::polar(1.,m*phi);}double z=0;for(int m=0;m<=6;m++){double norm=1;for(int n=6-m+1;n<=6+m;n++)norm/=n;z+=(m?2:1)*norm*std::norm(c[m]);}return nb?sqrt(z)/nb:0;}
struct RNG{std::mt19937 g;std::uniform_real_distribution<double> u{0,1};std::uniform_int_distribution<int> idx{0,N-1};RNG(unsigned seed):g(seed){} double un(){return u(g);}};
double trial(const X&x,double L,int i,const V&p,bool weight){double w=0;for(int j=0;j<N;j++)if(j!=i){double r=dist(p,x[j],L);if(r<1)return -1;if(weight)w+=bump(r);}return w;}
int sweep(State&s,double la,RNG&r,double& W){int ac=0;for(int k=0;k<N;k++){int i=r.idx(r.g);V p=s.x[i];for(int j=0;j<3;j++){p[j]+=.12*(2*r.un()-1);if(p[j]<0)p[j]+=s.L;else if(p[j]>=s.L)p[j]-=s.L;}double wn=trial(s.x,s.L,i,p,la!=0);if(wn<0)continue;double dw=la?wn-trial(s.x,s.L,i,s.x[i],true):0;if(la*dw<=0||log(r.un())<-la*dw){s.x[i]=p;W+=dw;ac++;}}return ac;}

bool volume_move(State& s,double p,double x,RNG& r,double& W){double dl=.004*(2*r.un()-1),L=s.L*exp(dl/3);if(L<=3.4)return false;State cand=s;double scale=L/s.L;cand.L=L;for(auto &pt:cand.x)for(auto &q:pt)q*=scale;double wn=energy(cand.x,L);if(wn<0)return false;double loga=(N+1)*dl-p*(L*L*L-s.L*s.L*s.L)-(x?x*(wn-W):0);if(loga>=0||log(r.un())<loga){s=std::move(cand);W=wn;return true;}return false;}

double vminimum(const State&s){double mn=1e99;for(int i=0;i<N;i++)for(int j=0;j<i;j++)mn=std::min(mn,dist(s.x[i],s.x[j],s.L));return std::max(pow(s.L/sqrt(mn),3),pow(3.4,3));}
bool heatbath(State&s,double p,RNG&r,double&W){double vmin=vminimum(s),v,a=p-N/vmin;if(a>0){do{v=-log1p(-r.un())/a;}while(log(r.un())>N*(log1p(v/vmin)-v/vmin));v+=vmin;}else{std::gamma_distribution<double>g(N+1,1/p);do{v=g(r.g);}while(v<=vmin);}double L=cbrt(v);State cand=s;for(auto&pt:cand.x)for(auto&q:pt)q*=L/s.L;cand.L=L;double w=energy(cand.x,L);if(w<0||L<=3.4)throw std::runtime_error("heatbath invalid");s=std::move(cand);W=w;return true;}
int main(int argc,char**argv){if(argc!=4)return 1;int m=atoi(argv[1]),f=atoi(argv[2]),rep=atoi(argv[3]);double p=10.9216,v=f?1.07611:.97580;RNG r(50461207+100*f+10*rep);State s=fcc(f?.65:1/v);double W=energy(s.x,s.L);int prep=0;if(f){for(int k=0;k<4000;k++)sweep(s,0,r,W);double target=cbrt(N*v);for(;prep<40000&&s.L>target;prep++){sweep(s,0,r,W);double L=std::max(target,s.L*exp(-.0005));State cand=s;cand.L=L;for(auto&pt:cand.x)for(auto&q:pt)q*=L/s.L;if(energy(cand.x,L)>=0)s=std::move(cand);}if(s.L>target)throw std::runtime_error("compression failed");}W=energy(s.x,s.L);if(W<0)throw std::runtime_error("initial overlap");auto update=[&](){return m?heatbath(s,p,r,W):volume_move(s,p,0,r,W);};for(int k=0;k<12000;k++){sweep(s,0,r,W);update();}std::ofstream o("hb_"+std::to_string(m)+"_"+std::to_string(f)+"_"+std::to_string(rep)+".csv");o<<std::setprecision(14)<<"sweep,w,v,q6,bragg,vmin\n";long long ac=0,av=0;auto t=std::clock();for(int k=1;k<=24000;k++){ac+=sweep(s,0,r,W);av+=update();if(k%40==0){double exact=energy(s.x,s.L);if(exact<0||s.L<=3.4)throw std::runtime_error("consistency");o<<k<<','<<exact/N<<','<<pow(s.L,3)/N<<','<<q6(s.x,s.L)<<','<<order(s.x,s.L)<<','<<vminimum(s)/N<<'\n';}}std::cerr<<"prep="<<prep<<" accept="<<double(ac)/(24000*N)<<" volume_accept="<<double(av)/24000<<" cpu="<<double(std::clock()-t)/CLOCKS_PER_SEC<<'\n';}
