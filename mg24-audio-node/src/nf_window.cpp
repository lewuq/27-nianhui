#include "nf_window.h"

#include <stdio.h>

namespace nf {

int format_nf1(char* out, size_t capacity, int node_id, uint32_t sequence,
               uint32_t uptime_ms, uint32_t sample_count, double mean_square,
               uint32_t peak_abs, uint32_t rail_count) {
  if (!out || capacity == 0) return 0;
  // Match the original frame layout byte-for-byte:
  // NF1,id,seq,uptime_ms,count,mean_square(4dp),peak_abs,rail_count\n
  return snprintf(out, capacity, "NF1,%d,%lu,%lu,%lu,%.4f,%lu,%lu\n",
                  node_id, static_cast<unsigned long>(sequence),
                  static_cast<unsigned long>(uptime_ms),
                  static_cast<unsigned long>(sample_count), mean_square,
                  static_cast<unsigned long>(peak_abs),
                  static_cast<unsigned long>(rail_count));
}

}  // namespace nf
