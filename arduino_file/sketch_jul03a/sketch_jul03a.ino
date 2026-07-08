#include <Wire.h>
#include <SensirionI2CSps30.h>


void setup() {
  Wire.begin(23, 22);
  sps30.begin(Wire);
}

void loop() {
}
