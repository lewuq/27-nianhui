#include <Arduino.h>
#include <SilabsMicrophoneAnalog.h>

#include "nf_window.h"

#ifndef NODE_ID
#define NODE_ID 1
#endif
#ifndef REPORT_MS
#define REPORT_MS 40
#endif

static_assert(NODE_ID >= 1 && NODE_ID <= 3, "Invalid microphone ID");

namespace {

constexpr size_t blockSize = 1024;
constexpr uint32_t reportMs = REPORT_MS;
constexpr uint32_t warmupMs = 100;  // drop ADC/mic power-up transient
constexpr uint32_t staleMs = 200;   // restart DMA if no block arrives
constexpr uint32_t restartGapMs = 100;

MicrophoneAnalog mic(PC9, PC8);
uint32_t capture[blockSize];
uint32_t samples[blockSize];
volatile bool ready = false;
volatile bool sampling = false;

void completed() { ready = true; }

nf::Window window;
uint32_t lastReport = 0;
uint32_t sequence = 0;
uint32_t startedAt = 0;
uint32_t lastBlockAt = 0;

void startSampling() {
  mic.startSampling(completed);
  sampling = true;
}

void stopSampling() {
  if (sampling) {
    mic.stopSampling();
    sampling = false;
  }
}

void sendWindow(uint32_t now) {
  char frame[96];
  nf::format_nf1(frame, sizeof(frame), NODE_ID, sequence++, now, window.count,
                 window.mean_square(), window.peak, window.rails);
  Serial.print(frame);
  window.reset();
  lastReport = now;
}

}  // namespace

void setup() {
  Serial.begin(115200);
  mic.begin(capture, blockSize);
  startSampling();
  startedAt = millis();
  lastBlockAt = startedAt;

  Serial.print("NF2,");
  Serial.print(NODE_ID);
  Serial.print(",REPORT_MS=");
  Serial.println(reportMs);
}

void loop() {
  const uint32_t now = millis();
  if (!ready) {
    if (now - lastBlockAt > staleMs) {
      stopSampling();
      startSampling();
      lastBlockAt = now;
    }
    return;
  }
  stopSampling();
  memcpy(samples, capture, sizeof(samples));
  ready = false;
  startSampling();
  lastBlockAt = now;

  // Discard the power-up transient so the first frames carry real audio.
  if (now - startedAt < warmupMs) return;

  window.add(nf::analyze_block(samples, blockSize));

  if (now - lastReport >= reportMs) {
    sendWindow(now);
  }
}
