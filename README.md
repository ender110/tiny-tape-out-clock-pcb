# tiny-tape-out-clock-pcb

[打开 KiCad 9 工程](hardware/TT07-Clock.kicad_pro) · [器件清单](hardware/BOM.csv) · [原理图说明和验证步骤](hardware/Design.md)

A3K 为 TT07 项目 909 的四层布线评审版。[PCB](hardware/TT07-Clock.kicad_pcb) 尺寸 58 × 24 × 0.8 mm，正面采用一只 0.56 英寸四位一体数码管，背面有 1454 独立电池位、USB-C、TT07、ATtiny10 和双 NMOS。用 KiCad 9 打开 PCB，按 Alt+3 查看随工程提供的 [3D 模型](hardware/3d)。

A3K 已修正两处侧按键的安装面禁布区、局部走线和 3D 模型。详见[封装复核记录](hardware/Footprint-review.md)和[原尺寸试配图](hardware/TT07-Fit.pdf)。

KiCad 9 检查结果为 ERC 违规 0、DRC 违规 0、未连接项 0、原理图与 PCB 差异 0。可从 [A2 未布线版本](https://github.com/ender110/tiny-tape-out-clock-pcb/commit/a383752d3db478d1af06749c9d0b0504da5a5739) 对照布局变化。

**本版仅供评审。** FJ5462AH 的中间冒号、引脚顺序和排距仍待实测。电芯焊片、USB-C 焊点高度及修订后的按键焊盘也需核对。本工程未含 ATtiny10 固件。

![A3K 背面](hardware/Rear.png)
