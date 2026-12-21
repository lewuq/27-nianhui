#pragma once
#include <stddef.h>
#include <stdint.h>

// Pure signal-analysis helpers for the MG24 audio node.
// Kept free of Arduino/SiLabs headers so they can be unit-tested on the host.

namespace nf {

static constexpr int kAdcMax = 4095;
static constexpr int kAdcMin = 0;

struct BlockStats {
  uint64_t energy = 0;  // sum of squared deviations from the block mean
  uint32_t peak = 0;    // largest absolute deviation from the block mean
  uint32_t rails = 0;   // count of samples on the ADC boundary (0 or >= 4095)
  uint32_t count = 0;   // number of samples analysed
  uint32_t mean = 0;    // rounded block mean, reported for diagnostics
};

// Compute the statistics for one block of raw 12-bit ADC samples.
// The mean is removed first so a DC offset does not inflate the energy.
inline BlockStats analyze_block(const uint32_t* samples, size_t n) {
  BlockStats s{};
  if (!samples || n == 0) return s;

  uint64_t sum = 0;
  for (size_t i = 0; i < n; ++i) sum += samples[i];
  const uint32_t mean = static_cast<uint32_t>((sum + n / 2) / n);

  for (size_t i = 0; i < n; ++i) {
    const uint32_t x = samples[i];
    const int32_t diff = static_cast<int32_t>(x) - static_cast<int32_t>(mean);
    const uint32_t a = static_cast<uint32_t>(diff < 0 ? -diff : diff);
    s.energy += static_cast<uint64_t>(a) * static_cast<uint64_t>(a);
    if (a > s.peak) s.peak = a;
    if (x == 0 || x >= static_cast<uint32_t>(kAdcMax)) s.rails++;
  }
  s.count = static_cast<uint32_t>(n);
  s.mean = mean;
  return s;
}

// Running window that accumulates blocks until a report is due.
struct Window {
  uint64_t energy = 0;
  uint32_t count = 0;
  uint32_t peak = 0;
  uint32_t rails = 0;

  void reset() { energy = 0; count = 0; peak = 0; rails = 0; }

  void add(const BlockStats& b) {
    energy += b.energy;
    count += b.count;
    if (b.peak > peak) peak = b.peak;
    rails += b.rails;
  }

  // Mean square (energy / sample count); returns 0 when empty.
  double mean_square() const {
    return count ? static_cast<double>(energy) / static_cast<double>(count) : 0.0;
  }
};

// Format one NF1 protocol line.
// Returns the number of bytes that would have been written (snprintf semantics);
// the buffer is always NUL-terminated when capacity > 0.
int format_nf1(char* out, size_t capacity, int node_id, uint32_t sequence,
               uint32_t uptime_ms, uint32_t sample_count, double mean_square,
               uint32_t peak_abs, uint32_t rail_count);

}  // namespace nf
