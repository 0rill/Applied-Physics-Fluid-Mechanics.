#include "estimator.h"
#include "replay.h"
const bool REPLAY=true; // false = three virtual potentiometers
Estimator estimator;
unsigned long nextSample=0, sampleIndex=0;
void setup(){Serial.begin(115200);pinMode(LED_BUILTIN,OUTPUT);nextSample=millis();}
void loop(){
 if(REPLAY && sampleIndex>=N_REPLAY)return;
 if((long)(millis()-nextSample)<0)return;
 nextSample+=1000;
 uint16_t x,y,u;
 if(REPLAY){x=pgm_read_word(&replay[sampleIndex][0]);y=pgm_read_word(&replay[sampleIndex][1]);u=pgm_read_word(&replay[sampleIndex][2]);}
 else{x=analogRead(A0);y=analogRead(A1);u=analogRead(A2);}
 Estimate e=estimator.push(x,y,u);
 digitalWrite(LED_BUILTIN,e.label>0?HIGH:LOW);
 Serial.print("t_s:");Serial.print(sampleIndex);
 Serial.print("\th1_m:");Serial.print(x*.8f/1023.f,5);
 Serial.print("\th2_m:");Serial.print(y*.8f/1023.f,5);
 Serial.print("\tqin_Lmin:");Serial.print(u*.00025f/1023.f*60000.f,4);
 Serial.print("\talpha:");Serial.print(e.a,6);
 Serial.print("\tbeta:");Serial.print(e.b,6);
 Serial.print("\tclass:");Serial.println(e.label);
 sampleIndex++;
}
