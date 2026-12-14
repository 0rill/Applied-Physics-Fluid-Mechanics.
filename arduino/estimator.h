#pragma once
#include <math.h>
#include <stdint.h>
struct Estimate { float a,b; int label; };
class Estimator {
 static const int W=30, N=31;
 float h1[N]={},h2[N]={},q[N]={}; unsigned long count=0;
 static float f1(float a,float b){float d=a-b; return .00045f*(d>=0?1.f:-1.f)*sqrtf(fabsf(d));}
 static float f2(float b){return .00034f*sqrtf(b>0?b:0);}
 public:
 Estimate push(uint16_t x,uint16_t y,uint16_t u){
 int i=count%N; h1[i]=x*.8f/1023.f; h2[i]=y*.8f/1023.f; q[i]=u*.00025f/1023.f; count++;
 if(count<N)return {NAN,NAN,-1};
 int j=(i+1)%N; float s1=0,s2=0,v=0;
 for(int k=0;k<W;k++){int p=(j+k)%N,r=(p+1)%N; s1+=.5f*(f1(h1[p],h2[p])+f1(h1[r],h2[r])); s2+=.5f*(f2(h2[p])+f2(h2[r]));v+=q[p];}
 if(fabsf(s1)<=W*1e-5f||s2<=W*1e-5f)return {NAN,NAN,-1};
 float d1=.025f*(h1[i]-h1[j]),d2=.030f*(h2[i]-h2[j]);float a=(v-d1)/s1,b=(v-d1-d2)/s2;return {a,b,(a<.8f?1:0)+(b<.8f?2:0)};
 }
};
