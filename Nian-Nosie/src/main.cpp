#include <Arduino.h>
#include <SilabsMicrophoneAnalog.h>

static_assert(NODE_ID >= 1 && NODE_ID <= 3, "Invalid microphone ID");
namespace {
constexpr size_t blockSize = 1024;
constexpr unsigned reportMs = 40;
MicrophoneAnalog mic(PC9, PC8);
uint32_t capture[blockSize], samples[blockSize];
volatile bool ready = false;
void completed() { ready = true; }

struct Window {
  uint64_t energy = 0;
  uint32_t count = 0, peak = 0, rails = 0;

  void addBlock() {
    uint32_t sum = 0;
    for (auto x : samples) sum += x;
    const int mean = (sum + blockSize / 2) / blockSize;
    for (auto x : samples) {
      const uint32_t a = abs(int(x) - mean);
      energy += a * a;
      if (a > peak) peak = a;
      rails += (x == 0 || x >= 4095);
    }
    count += blockSize;
  }

  void send(uint32_t now) {
    static unsigned long sequence = 0;
    char frame[96];
    snprintf(frame, sizeof(frame), "NF1,%d,%lu,%lu,%lu,%.4f,%lu,%lu\n",
             NODE_ID, sequence++, (unsigned long)now, (unsigned long)count,
             double(energy) / count, (unsigned long)peak, (unsigned long)rails);
    Serial.print(frame);
  }
};
Window window;
uint32_t lastReport;
}

void setup() {
  Serial.begin(115200);
  mic.begin(capture, blockSize);
  mic.startSampling(completed);
}

void loop() {
  if (!ready) return;
  mic.stopSampling();
  memcpy(samples, capture, sizeof(samples));
  ready = false;
  mic.startSampling(completed);
  window.addBlock();
  const uint32_t now = millis();
  if (now - lastReport >= reportMs) {
    window.send(now);
    window = {};
    lastReport = now;
  }
}
