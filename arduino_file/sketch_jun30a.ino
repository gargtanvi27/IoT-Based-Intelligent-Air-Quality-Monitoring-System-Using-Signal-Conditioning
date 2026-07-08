#include <WiFi.h>
#include <PubSubClient.h>
#include <ArduinoJson.h>

//======================
// WiFi Credentials
//======================

const char* ssid = "Tanvi's F56";
const char* password = "12345678";

//======================
// MQTT
//======================

const char* mqtt_server = "broker.hivemq.com";
const int mqtt_port = 1883;
const char* topic = "tanvi/airquality";

WiFiClient espClient;
PubSubClient client(espClient);

//======================
// MQ135 Configuration
//======================

const int ADC_PIN = 34;
const int BUZZER_PIN = 25;

const float VCC = 5.0;
const float ADC_REF = 3.3;
const int ADC_RES = 4095;

const float RL = 10000.0;
const float SCALE_CORRECTION = 43.0 / 33.0;

float R0 = 63500.0;

//======================
// Read Sensor
//======================

float readADC() {

  long sum = 0;

  for (int i = 0; i < 20; i++) {

    sum += analogRead(ADC_PIN);

    delay(5);

  }

  return sum / 20.0;

}

float getMeasuredVoltage(float adc) {

  return adc * (ADC_REF / ADC_RES);

}

float getRealVoltage(float v) {

  return v * SCALE_CORRECTION;

}

float getRs(float V) {

  if (V <= 0.05)
    return 999999;

  return RL * (VCC - V) / V;

}

float getRatio(float Rs) {

  return Rs / R0;

}

//======================
// Air Quality
//======================

String getAirQuality(float ratio) {

  if (ratio >= 0.95)
    return "GOOD";

  else if (ratio >= 0.80)
    return "MODERATELY GOOD";

  else if (ratio >= 0.65)
    return "MODERATE";

  else if (ratio >= 0.45)
    return "MODERATELY BAD";

  else
    return "BAD";

}

//======================
// Buzzer
//======================

void handleBuzzer(float ratio) {

  if (ratio >= 0.80) {

    digitalWrite(BUZZER_PIN, LOW);

  }

  else if (ratio >= 0.65) {

    digitalWrite(BUZZER_PIN, HIGH);

    delay(200);

    digitalWrite(BUZZER_PIN, LOW);

    delay(800);

  }

  else if (ratio >= 0.45) {

    digitalWrite(BUZZER_PIN, HIGH);

    delay(200);

    digitalWrite(BUZZER_PIN, LOW);

    delay(400);

  }

  else {

    digitalWrite(BUZZER_PIN, HIGH);

    delay(100);

    digitalWrite(BUZZER_PIN, LOW);

    delay(100);

  }

}

//======================
// WiFi
//======================

void setupWiFi() {

  Serial.print("Connecting to WiFi");

  WiFi.begin(ssid, password);

  while (WiFi.status() != WL_CONNECTED) {

    delay(500);

    Serial.print(".");

  }

  Serial.println();

  Serial.println("WiFi Connected");

  Serial.print("IP : ");

  Serial.println(WiFi.localIP());

}

//======================
// MQTT
//======================

void reconnectMQTT() {

  while (!client.connected()) {

    Serial.print("Connecting to MQTT...");

    if (client.connect("ESP32_AirQuality")) {

      Serial.println("Connected");

    }

    else {

      Serial.print("Failed : ");

      Serial.println(client.state());

      delay(2000);

    }

  }

}

//======================
// Setup
//======================

void setup() {

  Serial.begin(115200);

  analogReadResolution(12);

  analogSetAttenuation(ADC_11db);

  pinMode(BUZZER_PIN, OUTPUT);

  randomSeed(analogRead(35));

  setupWiFi();

  client.setServer(mqtt_server, mqtt_port);

}

//======================
// Loop
//======================

void loop() {

  if (!client.connected())
    reconnectMQTT();

  client.loop();

  float adc = readADC();

  float Vm = getMeasuredVoltage(adc);

  float Vr = getRealVoltage(Vm);

  float Rs = getRs(Vr);

  float ratio = getRatio(Rs);

  String quality = getAirQuality(ratio);

  handleBuzzer(ratio);

  // Estimated values from MQ135

  int co2 = map((int)adc, 0, 4095, 400, 1500);

  int voc = map((int)adc, 0, 4095, 100, 800);

  // Random values

  int pm25 = random(20, 150);

  int pm10 = random(30, 180);

  int temperature = random(22, 36);

  int humidity = random(35, 75);

  // Create JSON

  StaticJsonDocument<256> doc;

  doc["pm25"] = pm25;

  doc["pm10"] = pm10;

  doc["co2"] = co2;

  doc["temperature"] = temperature;

  doc["humidity"] = humidity;

  doc["voc"] = voc;

  char message[256];

  serializeJson(doc, message);

  client.publish(topic, message);

  Serial.println("--------------------------------");

  Serial.print("ADC : ");

  Serial.println(adc);

  Serial.print("Ratio : ");

  Serial.println(ratio);

  Serial.print("Air Quality : ");

  Serial.println(quality);

  Serial.println("MQTT Published:");

  Serial.println(message);

  delay(2000);

}
