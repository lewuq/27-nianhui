# MG24 音频节点（XIAO MG24 Sense）

噪声节（Noise Fest）三路麦克风节点固件。每块板对应一个节点，`NODE_ID`
选择通道（`left` = 1，`center` = 2，`right` = 3）。

## 中文说明

### 编译

```bash
# PlatformIO Core 安装在 ~/.venvs/pio（软链到 ~/.local/bin/pio）。
# 平台与框架包位于 ~/.platformio（用户级全局缓存，不在工程内）。
pio run -e node            # 单板构建（NODE_ID=1）
pio run -e left            # NODE_ID=1
pio run -e center          # NODE_ID=2
pio run -e right           # NODE_ID=3
```

框架：`platform = Seeed-Studio/platform-seeedboards`（固定 tag `1.2.0`），
`board = seeed-xiao-mg24-sense`，Arduino 核心。

### 烧录

```bash
pio run -e node -t upload
```

通过板载 CMSIS-DAP 调试器用 OpenOCD 烧录。Linux 下需要为设备添加 udev 规则：

```
SUBSYSTEM=="usb", ATTR{idVendor}=="2886", MODE="0666"
SUBSYSTEM=="hidraw", ATTRS{idVendor}=="2886", MODE="0666"
SUBSYSTEM=="tty", ATTRS{idVendor}=="2886", MODE="0666"
```

### NVM3 / OpenThread 卡死恢复

固件链接的 Matter/OpenThread 栈会在 `0x08174000`（40 KB，到 `0x0817E000`）初始化
NVM3。如果烧录后无串口输出、停在 `sl_system_init` / OpenThread 初始化，擦除该区域并复位：

```bash
~/.platformio/packages/tool-openocd/bin/openocd \
  -s ~/.platformio/packages/tool-openocd/share/openocd/scripts \
  -f interface/cmsis-dap.cfg -f target/efm32s2_g23.cfg \
  -c "adapter speed 1000; init; reset halt; flash erase_address 0x08174000 0xa000; reset run; shutdown"
```

### 串口协议

`Serial` 是 USART0（PA8/PA9），经板载 USB-CDC 映射到 `/dev/ttyACM0`，115200 8N1。

启动时先输出一行诊断信息（中控不解析）：

```
NF2,<node_id>,REPORT_MS=40
```

之后约每 40 ms 输出一帧 NF1：

```
NF1,id,sequence,uptime_ms,sample_count,mean_square,peak_abs,rail_count
NF1,1,12,857,23552,66.9715,32,0
```

- 麦克风：MSM381ACT001 模拟麦克风，PC9/PC8，1024 点 DMA 块。
- 每个块先去直流，再累计能量、最大偏差和 ADC 触轨计数，归入上报窗口。
- 启动后约 100 ms 丢弃（上电瞬态）；若 200 ms 内没有收到 DMA 块则重启采样。

### 主机端测试

纯分析与格式化代码在 `src/nf_window.{h,cpp}`，可在主机上测试：

```bash
g++ -std=c++17 -Wall -Wextra -Isrc test/host/test_nf_window.cpp src/nf_window.cpp \
    -o /tmp/test_nf_window && /tmp/test_nf_window
```

---

## English

Firmware for the three microphone nodes of Noise Fest. One board per node,
`NODE_ID` selects the channel (`left` = 1, `center` = 2, `right` = 3).

### Build

```bash
# PlatformIO Core is installed in ~/.venvs/pio (symlinked to ~/.local/bin/pio).
# Platform and framework packages live in ~/.platformio (user-level cache).
pio run -e node            # single-board build (NODE_ID=1)
pio run -e left            # NODE_ID=1
pio run -e center          # NODE_ID=2
pio run -e right           # NODE_ID=3
```

Framework: `platform = Seeed-Studio/platform-seeedboards` (pinned to tag `1.2.0`),
`board = seeed-xiao-mg24-sense`, Arduino core.

### Flash

```bash
pio run -e node -t upload
```

Uploads over the on-board CMSIS-DAP probe with OpenOCD (`debug_tools` from the
Seeed platform). On Linux, the device interfaces need udev rules:

```
SUBSYSTEM=="usb", ATTR{idVendor}=="2886", MODE="0666"
SUBSYSTEM=="hidraw", ATTRS{idVendor}=="2886", MODE="0666"
SUBSYSTEM=="tty", ATTRS{idVendor}=="2886", MODE="0666"
```

### NVM3 / OpenThread hang recovery

The linked Matter/OpenThread stack initialises NVM3 at `0x08174000` (40 KB,
ending at `0x0817E000`). If the firmware hangs inside `sl_system_init` /
OpenThread with no serial output, erase that region and reset:

```bash
~/.platformio/packages/tool-openocd/bin/openocd \
  -s ~/.platformio/packages/tool-openocd/share/openocd/scripts \
  -f interface/cmsis-dap.cfg -f target/efm32s2_g23.cfg \
  -c "adapter speed 1000; init; reset halt; flash erase_address 0x08174000 0xa000; reset run; shutdown"
```

### Serial protocol

`Serial` is USART0 (PA8/PA9) routed through the board's USB-CDC to
`/dev/ttyACM0`, 115200 8N1.

At boot the node prints one diagnostic line (not consumed by the controller):

```
NF2,<node_id>,REPORT_MS=40
```

Then it streams one NF1 frame roughly every 40 ms:

```
NF1,id,sequence,uptime_ms,sample_count,mean_square,peak_abs,rail_count
NF1,1,12,857,23552,66.9715,32,0
```

- Microphone: MSM381ACT001 analog mic on PC9/PC8, 1024-sample DMA blocks.
- Each block is DC-removed; energy sum, peak deviation and ADC-rail counts are
  accumulated into a report window.
- The first ~100 ms after start is discarded (power-up transient); if no DMA
  block arrives for 200 ms the sampling is restarted.

### Host tests

Pure analysis/formatting code lives in `src/nf_window.{h,cpp}` and is tested on
the host:

```bash
g++ -std=c++17 -Wall -Wextra -Isrc test/host/test_nf_window.cpp src/nf_window.cpp \
    -o /tmp/test_nf_window && /tmp/test_nf_window
```
