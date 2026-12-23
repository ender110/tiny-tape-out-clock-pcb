# TT07 桌面钟 · A3K 布线评审

用 KiCad 9 打开 [TT07-Clock.kicad_pro](TT07-Clock.kicad_pro)，从根页左下角进入 Power 和 Display。随项目提供 Clock 符号库、USB-C 和按键封装、电芯焊片接口草案和 3D 模型，其他封装引用 KiCad 9 官方库。A3K 已完成四层布线和铺铜，尚未验证实物。**不要按本版下单生产或直接接入电芯。**

## 选型与采购

[BOM.csv](BOM.csv) 按型号、封装及原理图值分组，含位号、数量、MPN、立创编号和核对项。SW1 和 SW2 功能不同，采购时可合并为两个 SKRTLAE010。TP1～TP11 是铜测试点，不采购。C 编号来自 [JLCParts 目录快照 a300182](https://github.com/yaqwsx/jlcparts/tree/a30018252d72cdd8e33b2b709a558c46e0e8bc9f/data)。商城实时页及部分原厂资料访问受限，快照不能证明国内零售库存、代贴可用性或交期。正式采购前按 C 编号、制造商完整料号及封装三项复核。自备 U1，电芯另询供应商。

| 优先核实 | 暂选方案 | 核实结果及打样前的待办事项 |
|---|---|---|
| J1 | TYPEC-303-ACP16，C720628 | 目录快照 57,614 件。[讯普 Rev A 第 2 页](https://github.com/SCADYS-IO/docs.scadys.io/blob/760e35ab64851a1cc4c65d70fb29c750a381d7c1/static/assets/datasheets/mdd500-v0.2/TYPEC-303-ACP16.pdf)给出推荐顶视焊盘。已建本地封装。屏蔽脚穿板，需确认通孔焊接工艺。 |
| DS1 | [FJ5462AH，C46908](https://www.lcsc.com/product-detail/C46908.html) | 目录快照 1,208 件，每板用 1 件。已知为 0.56 英寸、红色四位共阴、12 脚直插，50.4 × 19 × 8 mm。原厂图未取得，暂按下述时钟型接口试排，**未确认该料号有中间冒号**。 |
| Q4～Q7 | Toshiba SSM6N56FE,LM，C146449 | 按 1=S1、2=G1、3=D2、4=S2、5=G2、6=D1 绘制。核对原厂顶视图、封装方向及 2.5 V 栅压下导通指标。 |
| Y1 | SX2M32.768KM20F30TNN，C2901603 | 32.768 kHz CMOS 有源振荡器，核对 1 脚 OE 逻辑、2 脚地、3 脚输出、4 脚供电和 2520 焊盘。 |
| L1 | YSMC2510S-2R2M，C4945100 | 2.2 µH，核对饱和电流、峰值限流、磁屏蔽及焊盘。检查 C12、C14、C15 直流偏置下有效电容和电源稳定性。 |
| BT1 | GRP1454M1，单节 4.20 V 充电 | 未查到可核实的立创现货。索取带绝缘焊片的机械图和电芯规格，确认温度、充电终止条件、连续和峰值电流、低压及短路保护。 |

## PCB 摆放与机械核对

打开 [PCB](TT07-Clock.kicad_pcb)，在 PCB 编辑器中按 Alt+3 查看 3D。默认装 1454。板框 **58 × 24 mm**，圆角 R1.2，暂按四层、板厚 0.8 mm。按键在上，正面只放一只四位一体数码管 DS1。背面朝向观察者时，左侧为电芯，U1 在中间两排通孔之间，直立式 J1 位于右下区域，右侧为启动和供电电路。USB 线从背面插入，外壳和支架要为插头和弯线留空间。

- J1 去掉贴装盖后约 8.94 × 3.16 × 6.4 mm，带盖高约 7.4 mm。图纸推荐板厚 0.8 ± 0.1 mm。16 个 0.30 × 0.87 mm 贴片焊盘，A5、B5 分接两路 CC。屏蔽脚中心距 4.80 × 4.30 mm，4 个 0.85 × 0.60 mm 金属化槽，外焊盘 1.35 × 1.10 mm。非金属定位孔间距 7.50 mm，一个圆孔 Ø0.52、一个槽孔 0.72 × 0.52 mm。须与板厂核对成品槽和公差。焊槽在显示件下方，USB 壳脚和焊锡不能顶到 DS1。装配时先焊 J1、检查焊点高度，再装 DS1。
- [DS1 试排封装](Clock.pretty/Clock4_CC_056_12P_Review.kicad_mod) 参考 KiCad 9 的 CC56-12GWA 孔位和段位顺序，假定居中两排各 6 脚，节距 2.54 mm，排距 15.24 mm，孔径 1 mm。具体孔位和引脚尺寸待核。背面两排焊点留出装配边界。模型中 DS1 用两条 0.8 mm 绝缘垫条抬高，位于中心左右各 19 mm 处，单条 3 × 12 mm。垫条是机械预留，未计入电子 BOM。用实测焊点高度确定最终厚度。
- [3d](3d) 下是本项目自建的简化 STEP 包络。94 个器件引用 19 种模型，11 个铜测试点不装件。另附 Cell1254.step，可在 BT1 属性中替换 Cell1454.step 比较占位。红色 12∶34 是静态示例，两点冒号为目标外观，未验证点亮效果。电芯焊片仅示意端点，需另行设计绝缘和固定。不能用这些模型加工模具或推断实际亮度。
- 无外壳时总厚度约 16 mm（显示件 8 + 绝缘垫 0.8 + PCB 0.8 + USB-C 6.4），未计公差、焊料、贴装盖、插头和外壳。打样前还需复核 U8 开关电流回路、输入保护路径及去耦位置。

## 四层布线与检查

本副本已修正按键安装面禁布区。详见[封装复核记录](Footprint-review.md)及[散件比对图](TT07-Fit.pdf)。

- F.Cu 为数码管面，承担信号走线并铺地。In1.Cu 承担电源及部分信号，SYS 主干宽 0.40 mm。In2.Cu 专用作接地平面，不走信号。B.Cu 为主要器件面，布置电源和信号并铺地。
- L1 旋转 180°，U8 的两个开关节点在 B.Cu 直接连接 L1，不换层。Y1 第 3 脚至 U1 第 50 脚的 32.768 kHz 主时钟线全程走 B.Cu，TP6 测试支线使用过孔。U1 去耦分布在相应电源脚附近，R22～R29 靠近显示器引脚，Q4～Q7 与对应电阻成组摆放。
- 811 段走线，144 个通孔过孔，外径 0.50 mm、钻孔 0.30 mm。最小线宽和铜间距均为 0.15 mm，孔到铜最小间距 0.25 mm，铜到板边最小间距 0.50 mm。KiCad 9 检查结果为 ERC 违规 0、DRC 违规 0、未连接项 0、原理图与 PCB 差异 0。检查仅覆盖当前网表、封装和设计规则。
- SW1 和 SW2 采用[本地按键封装](Clock.pretty/SKRTLAE010_NPTH025.kicad_mod)。保留定位孔位置及孔径，将 1 脚焊盘从 0.75 × 1.80 mm 缩至 0.75 × 1.66 mm，靠孔侧倒角。固定焊盘从 1.30 × 0.90 mm 缩至 1.30 × 0.78 mm。这样消除了 A2 的 8 处孔到铜间距错误。打样前须对照厂家图纸及样件检查焊脚覆盖和机械强度。
- 按键封装改自 [KiCad 9 官方库](https://gitlab.com/kicad/libraries/kicad-footprints) 的 `Button_Switch_SMD:SW_Push_1P1T-MP_NO_Horizontal_Alps_SKRTLAE010`，© 2025 KiCad Community，沿用 [CC BY-SA 4.0 及 KiCad 例外条款](https://www.kicad.org/libraries/license/)。

## 第 1 页 · 核心、启动和按键

- U1 依据 [TT07 官方板焊盘](https://github.com/TinyTapeout/breakout-pcb/blob/breakout-tt07/breakout-tt07-qfn/breakout-tt07-qfn.kicad_pcb)和[插座板](https://github.com/TinyTapeout/breakout-pcb/tree/main/breakout-tt06-qfn-socket)交叉核对。9 × 9 mm，节距 0.5 mm，裸焊盘 65 接地。[官方转接板勘误](https://github.com/TinyTapeout/breakout-pcb#tt07-qfn-breakout)涉及连接器的选址复位与递增线。独立芯片按焊盘 24 递增、25 复位布线。U2 固件可对调 PB0 与 PB1。
- 运行逻辑依据[流片提交](https://github.com/ender110/tt07-clock/tree/06e62234b91c5e0854619810968ef71996dbc96b/src)。Y1 连 U1.50，U1.51 是项目复位，U1.21 是芯片 RESETB，两个网络分开。MODE 和 ADD 低有效。未用数字输入固定到地，模拟端悬空，UIO4～7 是输出，禁止短接到地。
- ATtiny10 仅选址。冷启动先使 ENABLE、INCREMENT、SELECT_N 为低，等待稳压及振荡器启动。释放 SELECT_N，按[官方测试顺序](https://github.com/TinyTapeout/tinytapeout-07/blob/main/verilog/dv/mux/test_mux.py)向 INCREMENT 发送 [909 个脉冲](https://github.com/TinyTapeout/tinytapeout_www/blob/4de44635737535e7028ceb18e84e6e6ceee82670/content/chips/tt07/_index.md)，然后置 ENABLE 为高并保持输出休眠。R7/C2 时间常数 10 ms，U3 整形后释放 RUN_N。实际延迟随阈值变化。A3K 未含 MCU 固件，空白芯片不会自动选址。
- 优先预烧录。板上 TPI 必须断开 USB、电池及 R1～R4，确认无外部供电后才可给 TP1 单独供编程电压。TP2 为 RESET，TP3 为 DATA，TP4 为 CLK，TP5 为 GND，TP6 仅供观察 Y1。TPI 完成后撤编程电源、恢复四个 0 Ω 链接。**TT07 引脚不能接 5 V。**

## 第 2 页 · 供电与电芯接口

USB 仅取默认 5 V。CC1、CC2 各接 5.1 kΩ。F1 后的 U4 控制接入斜率，D4、Q1 负责 USB 优先的负载分配。Q1 源极在 SYS，漏极在 PACK_P，体二极管朝 SYS。U8 为固定 3.3 V 升降压，U9 从 3.3 V 生成 1.8 V。VIO 同供 VDDIO 与 VDDA，VCORE 供全部 VCCD。R20、R21 是两个测流断点，短接电阻需拆下再串表。

U5 按 4.20 V 单节锂电池设计，R15 为 39 kΩ，典型充电电流按 1000 / 39 ≈ 25.6 mA 估算。约相当于 108 mAh 电芯的 0.24 C 或 60 mAh 电芯的 0.43 C。以供方额定值和 U5 在该编程电阻下的实测充电曲线为准。A3K 未配电芯温度探头。**先用可吸收充电电流的电池模拟器验证，禁止在电芯规格未确认时充电。** 量产前落实温度联锁与保护策略。

U6、Q2、Q3 做低侧保护。CELL_N 与 GND 分离，电池负极、焊片及金属外壳不得经其他路径旁路保护。R18 为 1.5 Ω，若过流比较门限为 150 mV，含两个 MOS 的导通电阻后触发电流约 0.1 A。应以实际 DW01A 批次上下限验算。U7 在 SYS 约 3.08 V 时关停主转换器，保护 IC 是后备。验证电芯最低电压、关机后残余电流、低电量反复启动、插拔瞬态和异常充放电切断。只在阈值、延时及公差符合实际电芯要求后才可采用。过流测试使用限流模拟源和电子负载，禁止直接短接电芯。

### 1454 与 1254 的共用方式

- 背面单独分配 17 × 17 mm，电芯下方无其他背面器件，避开按键受力、USB 插拔和电感热源。BT1 库中两条装配圆直径为 14.5 和 12.2 mm，均为估计包络。
- 以封装局部坐标标记 1 正极 (7, −7) mm、2 负极 (7, 7) mm。焊盘各 2 × 2 mm，无锡膏层。布到底面时连同极性标记一起镜像。需要供应商按接口提供预焊绝缘极耳，或使用具有同样端点的转换片。外壳独立固定电芯，小电芯加绝缘定位环，焊片不承受装配力。
- 普通锂电芯在整板回流和清洗完成后装配。只能按供应商规定连接预焊极耳，不能直接焊电芯壳体。1254 仅在电压、端子、充放电电流和保护条件匹配时兼容。禁止一次纽扣电池及反装。
- 选型参考 [OpenEarable 电池配置](https://github.com/OpenEarable/open-earable-2/blob/f8f23ee84507373dc20910c4e870cc491bd40c4a/src/Battery/battery_profile.c)。其中 GRP1454M1 最小容量参考 108 mAh、典型 111 mAh。A3K 不按 CP1454 A4X 的 4.30 V 配置充电。

## 第 3 页 · 显示与外形

正面仅一只 DS1，显示 HH∶MM。相对 A1 移除 DS2、D5、D6 和 R30，R29 改为 680 Ω。默认从左向右为时十、时个、分十、分个。屏幕在板框内居中，左右各留 3.8 mm，上下各留 2.5 mm。

| DS1 试排引脚 | 连接 |
|---|---|
| 11、7、4、2、1、10、5 | A～G，分别经 R22～R28 至 TT07 |
| 12、9、8、6 | DIG1～DIG4，依次接 K3、K2、K1、K0 |
| 3 | 假定为冒号阳极，由 TT07 的 UO7 经 R29 驱动 |

[TT07 源码](https://github.com/ender110/tt07-clock/blob/06e62234b91c5e0854619810968ef71996dbc96b/src/project.v) 的 UO7 为独立闪烁信号。目标器件需要两个冒号光点可随公共阴极扫描点亮。参考封装的第 3 脚为小数点，不能据此断定候选器件有冒号。封装定版前用 3.3 V 限流电源串 1 kΩ，逐段、逐位实测，记录中间两点分别受哪个公共阴极选通，核对小数点是否误亮。若为纯小数点型、需单独的冒号阴极、两点串联需要更高电压或排列不符，必须重新选型或调整原理图与封装。

[GPIO 驱动能力](https://tinytapeout.com/specs/gpio/)为每脚 4 mA。以红光 2 V 典型压降估算，680 Ω 单段峰值约 1.9 mA，七段全亮的公共端约 13.4 mA。第 3 脚按单结约 2 V、680 Ω 暂估峰值约 1.9 mA，连同七段合计约 15.3 mA。冒号平均亮度取决于内部连接及扫描时序。实测需覆盖低正向压降、IO 电平与电阻公差。每位一颗双 NMOS，前级反相，后级灌电流。每位占空比 1/8，帧率 512 Hz。分别确认上电全灭、消隐间隔、位序、重影和室内亮度。

## 验证与样机测试

在此目录用 Python 3.9+ 和 KiCad 9 CLI 执行以下命令。若官方库未安装在默认目录，可向脚本传入 `--footprints` 指向包含各个 `.pretty` 文件夹的根目录。

```sh
python3 verify.py
kicad-cli pcb drc --all-track-errors --schematic-parity --exit-code-violations -o routing.rpt TT07-Clock.kicad_pcb
kicad-cli sch export pdf -o TT07-Clock.pdf TT07-Clock.kicad_sch
```

脚本执行 ERC、导出 XML 网表、核查关键连接、BOM 一致性及已分配封装的编号集合，并运行 PCB DRC 与原理图一致性检查。第二条命令可单独保存布线报告。所有 105 个位号已分配封装。编号集合相同无法证明引脚功能或物理朝向相同。

首板先用限流电源和电池模拟器检查电源与保护，再测 TP6 及 U1 的选址、复位波形。验证断开 USB 后 SYS 不掉到欠压阈值、ENABLE 保持有效、时间不中断。最终用核准电池从 08:00 连续亮屏运行至 10:00，记录电池端电流、温度和时间偏差。按额定容量打八折，108 mAh 和 60 mAh 的两小时电池端平均电流预算分别为 43.2 和 24 mA，已含转换损耗。[流片统计](https://github.com/TinyTapeout/tinytapeout-07/blob/main/projects/tt_um_ender_clock/stats/metrics.csv)缺失有效功耗值，续航需要实测。
