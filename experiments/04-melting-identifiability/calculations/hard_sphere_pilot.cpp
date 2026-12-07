#include <cmath>
#include <array>
#include <vector>
#include <random>
#include <iostream>
#include <fstream>
#include <iomanip>
#include <stdexcept>
#include <string>
using V=std::array<double,3>; using X=std::vector<V>;
constexpr double pi=3.14159265358979323846; constexpr int N=108;
double bump(double r2){if(r2<=1.45*1.45 || r2>=1.70*1.70)return 0.; double u=(std::sqrt(r2)-1.575)/.125; return std::exp(1.-1./(1.-u*u));}
double dist(const V&a,const V&b,double L){double s=0.; for(int k=0;k<3;++k){double t=a[k]-b[k]; if(t>L*.5)t-=L; else if(t<-.5*L)t+=L; s+=t*t;}return s;}
double energy(const X&x,double L){double W=0;for(int i=0;i<N;++i)for(int j=0;j<i;++j){double r=dist(x[i],x[j],L);if(r<1)return -1.;W+=bump(r);}return W;}
double local(const X&x,double L,int i,const V&pt){double W=0;for(int j=0;j<N;++j)if(j!=i){double r=dist(pt,x[j],L);if(r<1)return -1.;W+=bump(r);}return W;}
double order(const X&x,double L){double o=0;for(int k=0;k<3;++k){double a=0,b=0;for(auto &pt:x){double t=12*pi*pt[k]/L;a+=cos(t);b+=sin(t);}o+=(a*a+b*b)/(N*N);}return o/3;}
struct State{X x; double L;};
State fcc(double rho){State s; s.L=std::cbrt(N/rho);std::array<V,4> base={V{0,0,0},V{0,.5,.5},V{.5,0,.5},V{.5,.5,0}};for(int i=0;i<3;i++)for(int j=0;j<3;j++)for(int k=0;k<3;k++)for(auto &b:base)s.x.push_back(V{(i+b[0])*s.L/3,(j+b[1])*s.L/3,(k+b[2])*s.L/3});return s;}
void run(State &s,double la,double p,int ns,double step,unsigned seed,std::ostream* out){std::mt19937 rng(seed); std::uniform_real_distribution<double> u(0,1); std::uniform_int_distribution<int> index(0,N-1);auto &x=s.x;auto &L=s.L;double W=energy(x,L);if(W<0)throw std::runtime_error("overlap initial");long long ac=0,av=0;X xn(N);for(int sw=0;sw<ns;++sw){for(int i0=0;i0<N;++i0){int i=index(rng); V pt=x[i];for(int k=0;k<3;++k){pt[k]+=step*(2*u(rng)-1);if(pt[k]<0)pt[k]+=L;else if(pt[k]>=L)pt[k]-=L;}double wn=local(x,L,i,pt);if(wn<0)continue;double wo=local(x,L,i,x[i]),dw=wn-wo;if(la*dw<=0||log(u(rng))<-la*dw){x[i]=pt; W+=dw; ++ac;}}
 double dl=.035*(2*u(rng)-1),Ln=L*exp(dl/3),scale=Ln/L;for(int i=0;i<N;++i)for(int k=0;k<3;++k)xn[i][k]=x[i][k]*scale;double wn=energy(xn,Ln);if(wn>=0){double loga=(N+1)*dl-p*(Ln*Ln*Ln-L*L*L)-la*(wn-W);if(loga>=0||log(u(rng))<loga){x.swap(xn);L=Ln;W=wn;++av;}}
 if(out && (sw+1)%10==0){double exact=energy(x,L);if(exact<0||std::abs(exact-W)>1e-6)throw std::runtime_error("energy drift/overlap");*out<<sw+1<<','<<W/N<<','<<L*L*L/N<<','<<order(x,L)<<'\n';}}
 if(out)std::cerr<<"accept="<<double(ac)/(ns*N)<<" volaccept="<<double(av)/ns<<"\n";
}
int main(int argc,char**argv){if(argc!=4)return 1;int a=std::stoi(argv[1]),f=std::stoi(argv[2]),rep=std::stoi(argv[3]);double la=.03*a;unsigned seed=20261207+3000*a+100*f+10*rep;State s=fcc(f?.65:1.02);if(f){run(s,0,3,3000,.2,seed,nullptr);run(s,0,7,3000,.2,seed+1,nullptr);}run(s,la,10.92,4000,.12,seed+2,nullptr);std::string fn="samples_"+std::to_string(a)+"_"+std::to_string(f)+"_"+std::to_string(rep)+".csv";std::ofstream out(fn);out<<std::setprecision(14)<<"sweep,w_per_particle,v_per_particle,bragg\n";run(s,la,10.92,8000,.12,seed+3,&out);}
