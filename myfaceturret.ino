#include <Servo.h>
Servo xservo, yservo;
String inputString="";
int xpos = 90, ypos = 90;

void setup() {
  Serial.begin(9600);
  xservo.attach(9);
  yservo.attach(10);
  xservo.write(xpos);
  yservo.write(ypos);
}

void loop() {
  // put your main code here, to run repeatedly:
  while(Serial.available()) {
    inputString = Serial.readStringUntil('\r');
}
  Serial.println(inputString);
  int x_axis = inputString.substring(0, inputString.indexOf(',')).toInt();
  int y_axis = inputString.substring(inputString.indexOf(',')+1).toInt();
  int x = map(x_axis, 0, 1920, 180, 0);
  int y = map(y_axis, 0, 1080, 180, 0);
  xservo.write(x);
  yservo.write(y);
  Serial.print("first Interger: ");
  Serial.println(x);
  Serial.print("secound Integer: ");
  Serial.println(y);
}
