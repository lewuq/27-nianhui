// Host-side unit tests for the pure NF1 analysis/formatting code.
// Build & run from mg24-audio-node/:
//   g++ -std=c++17 -Wall -Wextra -Isrc test/host/test_nf_window.cpp
//       src/nf_window.cpp -o /tmp/test_nf_window && /tmp/test_nf_window

#include <cassert>
#include <cmath>
#include <cstdio>
#include <cstring>
#include <vector>

#include "nf_window.h"

static void test_flat_block() {
  std::vector<uint32_t> s(1024, 2048);
  auto b = nf::analyze_block(s.data(), s.size());
  assert(b.count == 1024);
  assert(b.mean == 2048);
  assert(b.energy == 0);
  assert(b.peak == 0);
  assert(b.rails == 0);
}

static void test_dc_removed() {
  // Constant DC offset must not create energy.
  std::vector<uint32_t> s(1024, 3000);
  for (size_t i = 0; i < s.size(); ++i) s[i] += (i % 2) ? 1 : 0;
  auto b = nf::analyze_block(s.data(), s.size());
  assert(b.mean == 3001);
  assert(b.energy == 512);  // 512 samples at +1, 512 at 0 around the rounded mean
  assert(b.peak == 1);
}

static void test_alternating() {
  std::vector<uint32_t> s(1024);
  for (size_t i = 0; i < s.size(); ++i) s[i] = (i % 2) ? 2200 : 2000;
  auto b = nf::analyze_block(s.data(), s.size());
  assert(b.mean == 2100);
  assert(b.energy == 1024ULL * 100 * 100);
  assert(b.peak == 100);
  assert(b.rails == 0);
}

static void test_rails() {
  std::vector<uint32_t> s(1024, 2048);
  s[0] = 0;
  s[1] = 4095;
  s[2] = 4095;
  auto b = nf::analyze_block(s.data(), s.size());
  assert(b.rails == 3);
  assert(b.peak > 2000);
}

static void test_window_accumulates() {
  nf::Window w;
  std::vector<uint32_t> s(1024, 2048);
  s[0] = 2047;
  auto b = nf::analyze_block(s.data(), s.size());
  w.add(b);
  w.add(b);
  assert(w.count == 2048);
  // Each block: one sample deviates by 1 -> energy 1 per block, over 2048 samples.
  assert(std::fabs(w.mean_square() - (2.0 / 2048.0)) < 1e-12);
  assert(w.peak == 1);
  w.reset();
  assert(w.count == 0 && w.energy == 0 && w.peak == 0 && w.rails == 0);
  assert(w.mean_square() == 0.0);
}

static void test_format() {
  char buf[96];
  int n = nf::format_nf1(buf, sizeof(buf), 2, 71, 3010, 4096, 123.5, 42, 0);
  assert(n > 0);
  assert(std::strcmp(buf, "NF1,2,71,3010,4096,123.5000,42,0\n") == 0);
}

static void test_format_truncation() {
  char buf[8];
  int n = nf::format_nf1(buf, sizeof(buf), 1, 0, 0, 1, 1.0, 0, 0);
  assert(n > (int)sizeof(buf) - 1);  // snprintf returns would-be length
  assert(buf[sizeof(buf) - 1] == '\0');
}

int main() {
  test_flat_block();
  test_dc_removed();
  test_alternating();
  test_rails();
  test_window_accumulates();
  test_format();
  test_format_truncation();
  std::puts("nf_window host tests: PASS");
  return 0;
}
