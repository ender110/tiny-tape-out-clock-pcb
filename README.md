# tiny-tape-out-clock-pcb

[KiCad 9 工程](hardware/TT07-Clock.kicad_pro) · [PCB](hardware/TT07-Clock.kicad_pcb) · [器件清单](hardware/BOM.csv) · [设计与验证](hardware/Design.md) · [封装复核](hardware/Footprint-review.md) · [原尺寸试配与记录表](hardware/TT07-Fit.pdf)

A4 是 [TT07 项目 909](https://github.com/ender110/tt07-clock) 的四层样机评审版，尺寸 58 × 24 × 0.8 mm。正面是一只 0.56 英寸四位共阴数码管，背面放置 TT07、ATtiny10、双 NMOS、USB-C 和可拆电池。用 KiCad 打开 PCB，按 Alt+3 查看 [3D 模型](hardware/3d)。

相比 [A3K](https://github.com/ender110/tiny-tape-out-clock-pcb/commit/8596b5588c4e180e40daf705032bf37652540170)，本版把缺少焊片图的 1454 换成 TinyCircuits ASR00011 带保护线束电池，J2 采用 JST SH 顶插座。旧焊片不再兼容。电池最小容量按 65 mAh 计，预留 20% 后，连续显示两小时的平均电流预算为 26 mA，待测。

用 KiCad 9 和 Python 3 运行 `python3 hardware/verify.py`。ERC、DRC、未连接项及原理图一致性检查均为零违规。用 AVR GCC 执行 `make -C hardware/firmware all test` 编译并测试[选址固件](hardware/firmware/selector.c)。板上 TPI 烧录必须先断开 USB、电池及 R1～R4。

**本版尚未验证实物。** 按试配表确认 FJ5462AH 的冒号、孔排、按键覆盖及 USB-C 焊点净空。使用电池模拟器验证充放电和保护后再评估接入电池。J2 的 1 脚负、2 脚正，必须先验线序。板上没有反接及电芯温度联锁。下图按标称尺寸展示，未装插头、引线和外壳。

![A4 背面](hardware/Rear.png)
