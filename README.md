![SEEED Studio · NOISE FEST 2027 噪声节](docs/images/cover.png)

<p align="center"><a href="video/noise-fest.mp4"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/icons/play-dark.svg"><img src="docs/icons/play.svg" width="22" height="22" align="absmiddle" alt=""></picture> <b>20 秒预告</b></a>　 <a href="#show"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/icons/controls-dark.svg"><img src="docs/icons/controls.svg" width="22" height="22" align="absmiddle" alt=""></picture> <b>离线彩排</b></a>　 <a href="#input"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/icons/board-dark.svg"><img src="docs/icons/board.svg" width="22" height="22" align="absmiddle" alt=""></picture> <b>硬件接线</b></a>　 <a href="#results"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/icons/ranking-dark.svg"><img src="docs/icons/ranking.svg" width="22" height="22" align="absmiddle" alt=""></picture> <b>成绩导出</b></a>　 <a href="#case"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/icons/enclosure-dark.svg"><img src="docs/icons/enclosure.svg" width="22" height="22" align="absmiddle" alt=""></picture> <b>打印外壳</b></a>　 <a href="#english"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/icons/globe-dark.svg"><img src="docs/icons/globe.svg" width="22" height="22" align="absmiddle" alt=""></picture> <b>English</b></a></p>

**三块麦克风，一块现场大屏。** 选手带着发声装置经过赛道，声浪随音量升高。裁判在另一块屏幕控制比赛，最后一秒结束，前三名自动上榜。

> **想先看效果？** 下载工程后双击 [start.bat](console/start.bat)，选择「模拟演示」→「手动运行」。无需连接硬件，全程离线。

<a id="stage"></a>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/icons/wave-dark.svg"><img src="docs/icons/wave.svg" width="26" height="26" align="absmiddle" alt=""></picture> 现场大屏　/　STAGE

**01　潮汐喷泉**　 ·　声浪抬升，粒子从浪尖喷出。

![潮汐喷泉](docs/images/stage-wave.jpg)

| 02 · 轨道转盘 | 03 · 赛车仪表 |
|---|---|
| ![转盘](docs/images/stage-orbit.jpg) | ![赛车](docs/images/stage-gauge.jpg) |

<a id="show"></a>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/icons/controls-dark.svg"><img src="docs/icons/controls.svg" width="26" height="26" align="absmiddle" alt=""></picture> 中控彩排　/　CONTROL

1. Windows 安装 Python 3 和 Edge 或 Chrome 后，双击 [console/start.bat](console/start.bat)。若默认浏览器不支持串口，复制 http://127.0.0.1:8727/ 到 Edge。运行时无需互联网，保留启动窗口。
2. 先用 **模拟演示**。点「打开大屏」，将独立窗口拖到扩展屏并按 F11。中控与大屏使用同一个浏览器配置文件，只开一个中控，保持中控可见。
3. 输入不重复的队名或个人名，最多 10 字。点击队名选中，用箭头调整出场顺序。手动只跑一轮。自动从当前队伍跑至队尾，换场 5 秒。暂停冻结计分，取消放弃本轮。赛程可设 3–180 秒。大屏默认以细条表示进度，亦可选择数字或隐藏。设置自动保存。
4. 比赛中可切换潮汐喷泉、轨道转盘、赛车仪表。动画幅度达到上限后积分仍能增长。队伍与成绩存储在当前浏览器本地，模拟与正式榜独立。同名重赛覆盖旧成绩，删除出场队伍保留历史排名。清空前请[导出成绩](#results)。

![中控预览](docs/images/control.png)

[▶ 观看演示](video/noise-fest.mp4)　 ·　[下载 Blender 工程](video/noise-fest.blend)　 ·　[查看中控源码](console/)

<a id="results"></a>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/icons/ranking-dark.svg"><img src="docs/icons/ranking.svg" width="26" height="26" align="absmiddle" alt=""></picture> 成绩交接　/　RESULTS

中控右侧「成绩榜」可导出当前模式所有已结算队伍。清榜前先下载。**正式交接只用 LIVE 文件**。以下文件直接来自演示榜下载测试。

- [CSV 示例](examples/demo-results.csv) · UTF-8 BOM，适合 Excel / WPS。对可能触发公式的名称添加单引号保护。
- [JSON 示例](examples/demo-results.json) · UTF-8，保留原队名。其他环节可读取 `schema = NF-results-1` 和 `results[]`。

| CSV | JSON | 示例 | 含义 |
|---|---|---|---|
| 名次 | rank | 1 | 按原始积分降序，从 1 开始。完全同分按记录顺序 |
| 模式 | mode | DEMO | DEMO 彩排，LIVE 正式 |
| 队伍或个人 | name | 声波引擎 | 参赛名称 |
| 综合积分 | score | 46.83 | 相对积分，最多两位小数 |
| 峰值 | peak | 51.2 | 最高单窗积分 |
| 有效秒数 | seconds | 10 | 不含暂停 |
| 结束时间UTC | finished_utc | 2027-01-15T08:00:00.000Z | UTC，旧版缺失时间留空或 null |

<a id="input"></a>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/icons/board-dark.svg"><img src="docs/icons/board.svg" width="26" height="26" align="absmiddle" alt=""></picture> 接线与烧录　/　HARDWARE

用带独立供电的 USB Hub 和三根数据线。进入 [mg24-audio-node](mg24-audio-node/)，使用 PlatformIO 的 SeeedStudio 平台，逐块连接并执行对应命令。三套环境共用 [main.cpp](mg24-audio-node/src/main.cpp)。

| 机位 | NODE_ID | 烧录命令 |
|---|---|---|
| 左 −45° | 1 | `pio run -e left -t upload` |
| 中 0° | 2 | `pio run -e center -t upload` |
| 右 +45° | 3 | `pio run -e right -t upload` |

关闭串口监视器，切到正式收音，点三次「连接 USB」，分别授权三个串口。观察每路 ADC 均方根读数，保持正常环境底噪并停止发声装置，校准 3 秒。断流约 300 ms、编号冲突或中控严重卡顿会阻断正式比赛，本轮作废，恢复后重新校准。CLIP 表示检测到 ADC 边界值，模拟前级也可能提前失真。

<a id="score"></a>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/icons/microphone-dark.svg"><img src="docs/icons/microphone.svg" width="26" height="26" align="absmiddle" alt=""></picture> 现场校准与评分　/　SCORING

- 三点以赛道中心标线为圆心，等高等距、开孔朝向一致。三个角度覆盖 90°。移动过程中距离会变化，请统一路线、举持高度、方向、通过速度和发声时长。建议裁判在相同起点手动开计时。
- 先用同一装置在中心重复三次，比较各路响应和总分，再走完全程复测。持续偏差时互换板位排查。底噪校准无法消除灵敏度差异、观众欢呼或背景音乐。现场扬声器请避免播放演示配乐。
- 每块板用 PC9 / PC8、1024 点 DMA，完成后停采、复制并重启，处理与下一次采集重叠，块间有短暂间隙。每块去直流，累计平方和，约 40 ms 上报一次。参见 [Seeed 麦克风示例](https://wiki.seeedstudio.com/xiao_mg24_sense_built_in_sensor/)。
- 主机约每 40 ms 读取各路最近值，逐路减底噪功率并截零，三路等权平均得到 P。按有效比赛时间加权平均得到 M。积分为 **20 log₁₀(1 + √M)**，峰值取单次融合 P 换算后的最大值。按未舍入积分降序。相对积分适合现场游戏，无法代表校准声压级或人耳主观响度。三路没有硬件同步，不提供定位或录音。

<a id="case"></a>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/icons/enclosure-dark.svg"><img src="docs/icons/enclosure.svg" width="26" height="26" align="absmiddle" alt=""></picture> 圆角外壳　/　ENCLOSURE

![MG24 Sense 外壳](docs/images/enclosure.png)

[上下壳 3MF](enclosure/mg24-enclosure.3mf) · [STEP 装配](enclosure/mg24-enclosure.step) · [底壳 STL](enclosure/mg24-base.stl) · [单色上盖 STL](enclosure/mg24-cover.stl) · [参数源码](enclosure/model.py)

- 每套装一块无排针 MG24 Sense，共打印三套。外形 26.4 × 28.8 × 10.6 mm，外角 R3.8，边缘倒角 0.85 mm。按 [Seeed 官方 KiCad 与 STEP](https://files.seeedstudio.com/wiki/XIAO_MG24/Getting_Start/XIAO_MG24_v1.0_KiCad_260114.zip) 定位，板槽单边留 0.25 mm。底壳承托，合盖后限位。
- USB-C 窗 12.6 × 5.65 mm，R1.25。U 形圆头悬臂与上盖一体，槽宽 0.65 mm，弹片厚约 0.81 mm。蜂窝朝向麦克风。底部 4 颗 M2 × 6 mm 塑料自攻螺丝，建议头径 ≤4 mm、头高 ≤1.7 mm，底孔 Ø2.3，上盖导孔 Ø1.68。先轻拧试配。
- 建议 PETG，0.4 mm 喷嘴、0.15 mm 层高，顶面向下打印。3MF 包含底壳与上盖两个部件。上盖表面仅保留蜂窝收音孔和圆头复位按钮。
- 已检查封闭网格、3MF 回读及官方 STEP 所含实体的交叠。官方模型未完整表示小元件。请先打印一套，检查 USB 插头、按键回弹与触发、螺丝咬合以及装壳前后收音差异。还未实物试装。
- Rebuild with Python and `pip install cadquery trimesh networkx lxml`, then `python enclosure/model.py`. For optional collision checks place the official STEP under the project root as `.local/mg24-reference.step`. Print one headerless-board sample first. Use four M2 × 6 mm plastic tapping screws from below. Verify clearance, button travel and acoustic response before printing the other two sets.

<details>
<summary><b>NF1 串口协议与数据帧　/　USB serial</b></summary>


115200 8N1，ASCII，每行 LF 结束。允许尾部追加字段，新格式请升级版本。接入点为 [receive()](console/control.js)。

```text
NF1,id,sequence,uptime_ms,sample_count,mean_square,peak_abs,rail_count
NF1,2,71,3010,4096,123.5000,42,0
```

依次为设备号、递增序号、板端毫秒、样本数、去直流均方值、最大绝对偏差、触及 ADC 边界的次数。只发送特征量。桌面端使用 Web Serial，双屏通过 BroadcastChannel 通信。

</details>

## English

**Noise Fest 2027** turns three XIAO MG24 Sense microphones into a local competition scoreboard. The audience display includes a particle fountain, rotating ring and racing gauge. The operator handles the queue, timing and input monitoring.

1. Install Python 3 and Edge or Chrome on Windows. Run `console/start.bat` and visit http://127.0.0.1:8727/ in that browser. No network connection is required during the event. Keep one controller visible. Click 打开大屏 and move the stage window to a second display. Press F11.
2. Start in 模拟演示 (demo). Add unique names, reorder with arrows and click a team to select it. 手动运行 runs one round. 自动运行 advances every round with a five-second break. 暂停 pauses or resumes. Browser storage keeps demo and live rankings separate. A rerun replaces the previous score for that name.
3. Flash each board separately using the table above from mg24-audio-node. Connect all three via a powered USB hub. Choose 正式收音 (live), grant each serial port access via 连接 USB and run 校准底噪 for three seconds without the contestant sound. Recalibrate after a dropout. Check for clipping.
4. Mount all microphones at the same height and radius. Use the same route, pace, orientation and timing. Test repeated passes with a reference source. Ambient cheers and position can affect results. Background subtraction does not match microphone gains.
5. NF1 sends AC mean square, absolute peak and rail counts over serial, with no raw audio. The controller subtracts each channel’s background power, clamps at zero, averages across channels and then across active time. The score is 20 log₁₀(1 + √M) for average power M. Peak uses the highest fused time slice. These are relative game points. Hardware synchronization and calibrated SPL measurement are outside this prototype.

**Export** completed standings from 成绩榜 using CSV for spreadsheets or JSON for software. Use LIVE for final results. DEMO is rehearsal only. See the [CSV](examples/demo-results.csv) and [JSON](examples/demo-results.json) examples. The timer supports a progress bar, digits or hidden mode.

### 项目目录 / Project files

| 目录 | 内容 |
|---|---|
| [mg24-audio-node](mg24-audio-node/) | 三路 MG24 收音程序 · PlatformIO |
| [console](console/) | 离线中控与大屏 · Windows 启动入口 |
| [enclosure](enclosure/) | 外壳工程与打印文件 · STEP / STL / 3MF |
| [video](video/) | 演示视频、Blender 工程与渲染脚本 |
| [docs/images](docs/images/) · [docs/icons](docs/icons/) | 界面预览、封面与像素图标 |
| [examples](examples/) | CSV 与 JSON 成绩样例 |

<details>
<summary><b>编译、测试与视频渲染　/　Reproduction</b></summary>


- Firmware build / 编译　`cd mg24-audio-node` → `pio run`
- Browser smoke test / 浏览器测试　`pip install playwright imageio-ffmpeg` → `python console/test_console.py` (Edge, simulated NF1 traffic)
- Reel / 视频　Keep **noise-fest.blend**, **canvas.mp4** and **pulse.wav** together in [video](video/). Blender 5.3 sequences the Canvas footage with fades and an original electronic cue. Run `python video/render.py --refresh` to regenerate from the UI on Windows. The 20-second 720p reel uses synthetic input and sample standings. Live three-board validation is pending.

</details>

---

<p align="center"><b>SEEED STUDIO　 /　 NOISE FEST 2027</b><br>Seeed New Logo 2022　·　<a href="console/OFL.txt">Montserrat Bold</a>　·　<a href="#stage">↑ 返回大屏</a></p>
