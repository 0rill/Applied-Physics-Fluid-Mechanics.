#include <iostream>
#include <fstream>
#include <sstream>
#include <string>
#include <iomanip>
#include "arduino/estimator.h"
int main(){std::ifstream in("data/replay_adc.csv");std::string s;std::getline(in,s);Estimator e;std::cout<<"t,alpha_cpp,beta_cpp,class\n"<<std::setprecision(9);while(std::getline(in,s)){std::stringstream ss(s);std::string x;int v[4];for(int k=0;k<4;k++){std::getline(ss,x,',');v[k]=std::stoi(x);}auto r=e.push(v[1],v[2],v[3]);std::cout<<v[0]<<','<<r.a<<','<<r.b<<','<<r.label<<'\n';}}
