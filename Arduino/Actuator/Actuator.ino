#include <EEPROM.h>

// Cover limit switches + L298
const int switch1Pin = 2, switch2Pin = 3;
const int in1 = 9, in2 = 11, ena = 10;
bool isOpen = false;

// Water–level sensors & pumps
const int sensorLowPin  = A3, sensorHighPin = A1;
const int outIn1 = 4, outIn2 = 5;   // pump OUT
const int inIn3  = 7, inIn4  = 8;   // pump IN
int lowCount = 0, highCount = 0;

void setup() {
  Serial.begin(115200);
  // Cover pins
  pinMode(switch1Pin, INPUT_PULLUP);
  pinMode(switch2Pin, INPUT_PULLUP);
  pinMode(in1, OUTPUT);
  pinMode(in2, OUTPUT);
  pinMode(ena, OUTPUT);
  stopMotor();
  // Water pins
  pinMode(sensorLowPin, INPUT);
  pinMode(sensorHighPin, INPUT);
  pinMode(outIn1, OUTPUT);
  pinMode(outIn2, OUTPUT);
  pinMode(inIn3, OUTPUT);
  pinMode(inIn4, OUTPUT);
  stopPumpOut();
  stopPumpIn();
  Serial.println("Actuator ready: OPEN, CLOSE, STATUS, CHANGEWATER");
}

void loop() {
  if (!Serial.available()) return;
  String cmd = Serial.readStringUntil('\n');
  cmd.trim();
  if (cmd.equalsIgnoreCase("OPEN")) {
    openCover(); isOpen = true;  Serial.println("STATE:OPENED");
  }
  else if (cmd.equalsIgnoreCase("CLOSE")) {
    closeCover(); isOpen = false; Serial.println("STATE:CLOSED");
  }
  else if (cmd.equalsIgnoreCase("STATUS")) {
    Serial.println(isOpen ? "STATE:OPENED" : "STATE:CLOSED");
  }
  else if (cmd.equalsIgnoreCase("CHANGEWATER")) {
    changeWater();
  }
  else {
    Serial.println("INVALID COMMAND");
  }
}

void openCover() {
  digitalWrite(in1,HIGH); digitalWrite(in2,LOW);
  analogWrite(ena,100);
  while(digitalRead(switch1Pin)==HIGH) delay(10);
  stopMotor();
}
void closeCover() {
  digitalWrite(in1,LOW); digitalWrite(in2,HIGH);
  analogWrite(ena,100);
  while(digitalRead(switch2Pin)==HIGH) delay(10);
  stopMotor();
}
void stopMotor() {
  analogWrite(ena,0);
  digitalWrite(in1,LOW); digitalWrite(in2,LOW);
}

void changeWater() {
  // Draining
  Serial.println("Draining...");
  runPumpOut(); lowCount=0;
  while(!confirmLowSensorDry()) delay(3000);
  stopPumpOut();
  Serial.println("Drain done. Refilling...");
  // Refilling
  runPumpIn(); highCount=0;
  while(!confirmHighSensorWet()) delay(3000);
  stopPumpIn();
  Serial.println("Refill done.");
}

bool confirmLowSensorDry() {
  float v = analogRead(sensorLowPin)*(5.0/1023.0);
  Serial.print("[LOW] "); Serial.print(v,3);
  if(v<4.995){ lowCount++; Serial.print(" LOW("+String(lowCount)+")"); }
  else { lowCount=0; Serial.print(" RESET"); }
  Serial.println();
  return lowCount>=2;
}
bool confirmHighSensorWet() {
  float v = analogRead(sensorHighPin)*(5.0/1023.0);
  Serial.print("[HIGH] "); Serial.print(v,3);
  if(v>=4.995){ highCount++; Serial.print(" HIGH("+String(highCount)+")"); }
  else { highCount=0; Serial.print(" RESET"); }
  Serial.println();
  return highCount>=2;
}

void runPumpOut()  { digitalWrite(outIn1,HIGH); digitalWrite(outIn2,LOW); }
void stopPumpOut() { digitalWrite(outIn1,LOW);  digitalWrite(outIn2,LOW); }
void runPumpIn()   { digitalWrite(inIn3, HIGH);  digitalWrite(inIn4,LOW); }
void stopPumpIn()  { digitalWrite(inIn3, LOW);   digitalWrite(inIn4,LOW); }
