#include <Arduino.h>

QueueHandle_t knobQueue;
SemaphoreHandle_t printLock;
volatile uint32_t blinkCount = 0;

void safePrint(const String &text) {
  xSemaphoreTake(printLock, portMAX_DELAY);   // wait for the key
  Serial.println(text);
  xSemaphoreGive(printLock);                  // give it back
}

void sensorTask(void *arg) {
  for (;;) {
    int raw = analogRead(34);                   // 0 to 4095
    xQueueOverwrite(knobQueue, &raw);           // always keep the newest value
    vTaskDelay(pdMS_TO_TICKS(100));             // 10 times a second
  }
}

void blinkTask(void *arg) {
  pinMode(2, OUTPUT);
  int raw = 2048;
  for (;;) {
    xQueuePeek(knobQueue, &raw, 0);             // read without removing
    int periodMs = map(raw, 0, 4095, 1000, 50); // turn the knob to blink faster
    digitalWrite(2, !digitalRead(2));
    blinkCount++;
    vTaskDelay(pdMS_TO_TICKS(periodMs / 2));
  }
}

void reportTask(void *arg) {
  for (;;) {
    int raw = 0;
    xQueuePeek(knobQueue, &raw, 0);
    safePrint("knob " + String(raw) + ", toggles " + String(blinkCount) +
              ", free heap " + String(ESP.getFreeHeap()) + " bytes");
    vTaskDelay(pdMS_TO_TICKS(2000));
  }
}

void setup() {
  Serial.begin(115200);
  knobQueue = xQueueCreate(1, sizeof(int));     // a queue holding one value
  printLock = xSemaphoreCreateMutex();
  //                     function    name      stack  arg   priority handle core
  xTaskCreatePinnedToCore(sensorTask, "sensor", 2048, NULL, 3, NULL, 1);
  xTaskCreatePinnedToCore(blinkTask,  "blink",  2048, NULL, 2, NULL, 1);
  xTaskCreatePinnedToCore(reportTask, "report", 4096, NULL, 1, NULL, 0);
}

void loop() {
  vTaskDelete(NULL);                            // the Arduino loop task is not needed
}
