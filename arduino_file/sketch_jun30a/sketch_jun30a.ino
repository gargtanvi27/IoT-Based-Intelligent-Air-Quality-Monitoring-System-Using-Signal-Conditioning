#include <WiFi.h>
#include <PubSubClient.h>
#include <ArduinoJson.h>
#include <Wire.h>

#include <SensirionI2cSps30.h>
#include <SensirionI2cSht4x.h>
//=====================================================
// WiFi Credentials
//=====================================================

const char* ssid = "Tanvi's F56";
const char* password = "12345678";

//=====================================================
// MQTT
//=====================================================

const char* mqtt_server = "broker.hivemq.com";
const int mqtt_port = 1883;
const char* topic = "tanvi/airquality";

WiFiClient espClient;
PubSubClient client(espClient);

//=====================================================
// Sensor Objects
//=====================================================

SensirionI2cSps30 sps30;
SensirionI2cSht4x sht40;


char errorMessage[256];
int16_t error;

//=====================================================
// MQ135
//=====================================================

const int ADC_PIN = 34;
const int BUZZER_PIN = 25;

const float VCC = 5.0;
const float ADC_REF = 3.3;
const int ADC_RES = 4095;

const float RL = 10000.0;
const float SCALE_CORRECTION = 43.0 / 33.0;

float R0 = 63500.0;

//=====================================================
// SPS30 Variables
//=====================================================

uint16_t pm1 = 0;
uint16_t pm25 = 0;
uint16_t pm4 = 0;
uint16_t pm10 = 0;

uint16_t nc05 = 0;
uint16_t nc1 = 0;
uint16_t nc25 = 0;
uint16_t nc4 = 0;
uint16_t nc10 = 0;

uint16_t particleSize = 0;

//=====================================================
// SHT40 Variables
//=====================================================

int temperature = 0;
int humidity = 0;


//=====================================================
// MQ135 Functions
//=====================================================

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

//=====================================================
// WiFi
//=====================================================

void setupWiFi() {

    Serial.print("Connecting to WiFi");

    WiFi.begin(ssid, password);

    while (WiFi.status() != WL_CONNECTED) {

        delay(500);
        Serial.print(".");

    }

    Serial.println();
    Serial.println("WiFi Connected");
    Serial.print("IP Address : ");
    Serial.println(WiFi.localIP());

}

//=====================================================
// MQTT
//=====================================================

void reconnectMQTT() {

    while (!client.connected()) {

        Serial.print("Connecting to MQTT...");

        if (client.connect("ESP32_AirQuality")) {

            Serial.println("Connected");

        } else {

            Serial.print("Failed : ");
            Serial.println(client.state());
            delay(2000);

        }
    }
}

//=====================================================
// Setup
//=====================================================

void setup() {

    Serial.begin(115200);

    analogReadResolution(12);
    analogSetAttenuation(ADC_11db);

    pinMode(BUZZER_PIN, OUTPUT);
    digitalWrite(BUZZER_PIN, LOW);

    // I2C Bus
    Wire.begin(22, 23);

    //-------------------------------------------------
    // SPS30
    //-------------------------------------------------

    sps30.begin(Wire, SPS30_I2C_ADDR_69);

    error = sps30.stopMeasurement();

    if (error) {

        errorToString(error, errorMessage, sizeof(errorMessage));
        Serial.print("SPS30 Stop Error : ");
        Serial.println(errorMessage);

    }

    error = sps30.startMeasurement(
                SPS30_OUTPUT_FORMAT_OUTPUT_FORMAT_UINT16);

    if (error) {

        errorToString(error, errorMessage, sizeof(errorMessage));
        Serial.print("SPS30 Start Error : ");
        Serial.println(errorMessage);

    }
    else {

        Serial.println("SPS30 Started");

    }
//-------------------------------------------------
// SHT40
//-------------------------------------------------

sht40.begin(Wire, SHT40_I2C_ADDR_44);

error = sht40.softReset();

delay(10);

uint32_t serialNumber = 0;

error = sht40.serialNumber(serialNumber);

if (error != 0) {

    errorToString(error, errorMessage, sizeof(errorMessage));
    Serial.print("SHT40 Error : ");
    Serial.println(errorMessage);

}
else {

    Serial.println("SHT40 Detected");

}

    //-------------------------------------------------
    // WiFi
    //-------------------------------------------------

    setupWiFi();

    //-------------------------------------------------
    // MQTT
    //-------------------------------------------------

    client.setServer(mqtt_server, mqtt_port);

    Serial.println("------------------------------------");
    Serial.println("System Ready");
    Serial.println("------------------------------------");

}

void loop() {

    if (!client.connected()) {
        reconnectMQTT();
    }

    client.loop();

    //--------------------------------------------------
    // MQ135
    //--------------------------------------------------

    float adc = readADC();

    float Vm = getMeasuredVoltage(adc);

    float Vr = getRealVoltage(Vm);

    float Rs = getRs(Vr);

    float ratio = getRatio(Rs);

    String quality = getAirQuality(ratio);

    handleBuzzer(ratio);

    //--------------------------------------------------
    // SPS30
    //--------------------------------------------------

    uint16_t dataReady = 0;

    error = sps30.readDataReadyFlag(dataReady);

    if (!error && dataReady) {

        error = sps30.readMeasurementValuesUint16(
                    pm1,
                    pm25,
                    pm4,
                    pm10,
                    nc05,
                    nc1,
                    nc25,
                    nc4,
                    nc10,
                    particleSize);

        if (error) {

            errorToString(error, errorMessage, sizeof(errorMessage));

            Serial.print("SPS30 Error : ");

            Serial.println(errorMessage);

        }

    }

//--------------------------------------------------
// SHT40
//--------------------------------------------------

delay(20);

float temp;
float hum;

error = sht40.measureLowestPrecision(temp, hum);

if (error != 0) {

    errorToString(error, errorMessage, sizeof(errorMessage));

    Serial.print("SHT40 Error : ");
    Serial.println(errorMessage);

}
else {

    temperature = round(temp);
    humidity = round(hum);

}

if (error != 0) {

    errorToString(error, errorMessage, sizeof(errorMessage));

    Serial.print("SHT40 Error : ");

    Serial.println(errorMessage);

}
  

    //--------------------------------------------------
    // Create JSON
    //--------------------------------------------------

    StaticJsonDocument<256> doc;

    doc["pm25"] = pm25;
    doc["pm10"] = pm10;
    doc["temperature"] = temperature;
    doc["humidity"] = humidity;
    doc["quality"] = quality;

    char message[256];

    serializeJson(doc, message);

    client.publish(topic, message);

    //--------------------------------------------------
    // Serial Monitor
    //--------------------------------------------------

    Serial.println("--------------------------------");

    Serial.print("PM2.5 : ");
    Serial.println(pm25);

    Serial.print("PM10 : ");
    Serial.println(pm10);

    Serial.print("Temperature : ");
    Serial.println(temperature);

    Serial.print("Humidity : ");
    Serial.println(humidity);

    Serial.print("Air Quality : ");
    Serial.println(quality);

    Serial.println("MQTT Published:");

    Serial.println(message);

    delay(2000);

}
