# TT07 桌面钟 · 封装复核记录

A4 在 [A3K](https://github.com/ender110/tiny-tape-out-clock-pcb/commit/8596b5588c4e180e40daf705032bf37652540170) 的 58 × 24 板框内改用带插头电池，保留侧按键禁布区、USB-C 和单体数码管。尺寸以 mm 计。[试配及上电记录](TT07-Fit.pdf) 第 2 页需按原尺寸打印。工程供评审，未验证样品及实时库存。

## SW1、SW2 必须留空安装面铜箔

依据 [Alps SKRTLAE010 产品页存档，第 1～3 页](https://github.com/lstavares84/signa/blob/5f40364dcd76a9ec5608fc76e6e2679a94c2d88f/hardware/revD/docs/ds/C110293.pdf)。第 2 页给出外形和定位柱，第 3 页标注 Prohibited area of copper tracks。两侧端子 1、3 在按键内部相连，工程将两脚同编号，中心端子 2 接地。两个直径 0.90 的定位孔中心距 4.25，与图纸一致。

- 以两个孔中点为原点，朝按头为正。图纸要求安装面横向 ±1.00、纵向 0.30～1.50 的矩形禁布。按 A3 存储的 B.Cu 地区填充多边形求交，两处各约 2.176 平方毫米，含地过孔位置，每处有一个地过孔和一段地线进入。原封装缺少规则区，原 DRC 无法检出。原按键信号线边缘恰好贴着禁区边界。
- A3K 在库及板上增加随器件变换的安装面规则区，每边外扩 0.05，禁止铜皮、导线、焊盘及过孔。两处接地过孔外移。SW1 在背面绕行，SW2 借用正面并增加一个过孔，避开 C12。重铺后两处与 B.Cu 地区的交集均为 0。内层保持连续回流。没有放宽 0.25 孔铜间距或添加豁免。
- 仍有一项工艺偏差。厂家标注的外端子焊盘为 0.75 × 1.80、固定焊盘 1.30 × 0.90。原厂固定焊盘至孔边仅 0.15，外端子矩形焊盘离孔更近，不能直接套用现有规则。保留 A3 缩短并局部倒角的焊盘，实际焊脚覆盖、焊接强度和装配偏差必须用样件验证。若不接受定制焊盘，先与板厂确认能否按厂家推荐图生产或另选按键。
- A3 的简化模型偏矮且按头伸出过多。参考外形为宽 4.50、含按头进深 3.40、高 3.30，按头直径 2.00，轴高 1.70，行程 0.20。A3K 用这些尺寸重建包络。按头距孔中心 2.05，板边距孔中心 2.025，名义只伸出 0.025，按到底会退入板边 0.175。外壳应给按头和推杆留足行程及公差，避免装配后预压或卡键。模型只是静态包络，未模拟公差和运动。

## DS1 保留 15.24 排距，待核实中间冒号

- [C46908 关联工程 BOM 说明](https://github.com/Pasqalup/GPS-Clock/blob/0ee3b4a55200cbfe4846de6e33038317d45768d4/pcb/CH455-PCB/README.md) 和[立创专业版工程](https://github.com/Pasqalup/GPS-Clock/blob/0ee3b4a55200cbfe4846de6e33038317d45768d4/pcb/CH455-PCB/ch455_module.epro)对应 FJ5462AH。工程内封装 b55e735d 的两排中心为 ±300 mil，间距 600 mil 即 15.24，脚距 100 mil 即 2.54。该库的 1～10 脚孔为 30 mil，11～12 脚孔为 36 mil。A3、A3K 均使用 1.00 成品孔和 1.60 焊盘，不能仅按第三方孔径缩孔。库名标注长 50.3，A3 取 50.4，外壳需复核实物。
- [另一份同料号封装](https://github.com/jacky4566/Veridian-Library-KiCad/blob/9aab3ffcf0bb2f1bc767a133bb0604449c480023/Veridian.pretty/FJ5462AH_LCD.kicad_mod)支持 15.24，但[另一库的孔排](https://github.com/halherta/mykicadlibrary/blob/40ebd6550441b65cc679c79cb75507016f000885/footprints/myparts.pretty/FJ5462AH.kicad_mod)为 13.91。两种图不能共用当前圆孔。不能据此判定市场上必然存在两种实物。优先保留和 C46908 直接关联的 15.24。
- 专业版工程符号 92b9ef52 将 3 脚称为 DP，[另一份符号](https://github.com/halherta/mykicadlibrary/blob/40ebd6550441b65cc679c79cb75507016f000885/schematics/myparts.kicad_sym)称 D1_D2。其它引脚与 A3 逐项一致。1 至 12 脚依次是 E、D、待测光点、C、G、DIG4、B、DIG3、DIG2、F、A、DIG1。符号上的光点图案无法证明内部连线。尚未取得可确认的 [C46908 原厂图](https://www.lcsc.com/datasheet/C46908.pdf)。
- [TT07 输出逻辑](https://github.com/ender110/tt07-clock/blob/06e62234b91c5e0854619810968ef71996dbc96b/src/project.v)在正常时钟状态下让 UO7 闪烁，[扫描逻辑](https://github.com/ender110/tt07-clock/blob/06e62234b91c5e0854619810968ef71996dbc96b/src/segment_show.v)依次选通四位。脱板用限流源 3.3 V 经 1 kΩ 接第 3 脚，每次仅将 12、9、8、6 中一脚接地，记录两点及各小数点。再按 A～G 验证各位。如果小数点随扫误亮、需第 5 个阴极或压降太高，需换型或修改驱动。先验证，避免直接改孔返工。

### 关于冒号的补充证据

[关联项目清单](https://github.com/Pasqalup/GPS-Clock/blob/0ee3b4a55200cbfe4846de6e33038317d45768d4/COMPONENT_LIST_BOM.csv)和[驱动程序](https://github.com/Pasqalup/ch32_gps_clock/blob/1288ab001cd64a1b56fc07cc000a25618d1a8797/clock_i2c.c#L158-L172)支持保留现有选型。该程序明确用第 3、4 位的 DP 驱动中间两点。按当前网表，优先测试 3 脚对 8、6 脚，再查 12、9 脚。TT07 不会单独关闭前两位的 DP。如果只是附加底部小数点发光，可在外壳面罩内侧贴不透光绝缘膜，试配图附有不同直径的裁切样例。没有中间两点时不能靠遮挡解决。未查到证据更充分且可原位直换的立创料号，暂不换成带 TM1637 的串行模块。

## BT1 与 J2

- 未获得 1454 成品焊片机械图。采用 [TinyCircuits ASR00011 原厂图](https://github.com/TinyCircuits/TinyCircuits-Batteries/blob/cd25e0acd4ade7666a09faa09f0c307596413e25/ASR00011_70mAh/2D/ASR00011_70mAh.pdf) 和 [2022 年完整规格书镜像](https://github.com/stuperbad/LED-Watch/blob/87e4ef3d96fec8ac28c0bd79373d4dcf28015d77/single-color/docs/datasheets/TinyCircuits-ASR00011-70mAh-datasheet.pdf)。标称 3.7 V、70 mAh，最小 65 mAh，4.20 V 充电，标准 35 mA，最大充放电各 70 mA，按 3.0 V 截止。充电温度 10～45 °C，放电 −10～45 °C。采购时确认随货保护板、容量与接线一致。
- 背面正视、按键在上、左上角为原点，向右向下为正。电池中心 (8.80, 14.44)，标称 15 × 15 × 5，最大 17 × 18 × 5.5，平面为 x = 0.30～17.30、y = 5.44～23.44。装配区四边各加 0.05，未给外壳定位误差、膨胀和导线留出保证值。实际最大电池距左板边仅 0.30，到 J2 最近固定焊盘水平距离 0.28。按 R1.2 圆角计算，最大包络的左下角距板边仅约 0.096。建议首批按实物尺寸筛选，装配夹具固定中心，不允许外壳压迫电池。出线 26 ± 5，须试装弯曲半径和拉力释放。电池位置与按键、主芯片和外露焊盘分开。所有焊接结束后加独立绝缘片及固定结构，防止毛刺、挤压和穿刺，不得回流或焊电芯。最大包络仅用来筛查，无法保证所有公差组合可装配。
- 插头为 SHR-02V-S-B。[官方 ASL2112 板](https://github.com/TinyCircuits/TinyCircuits-Tiny_Peripherals-Batt_Charger-ASL2112/blob/7a4bb1796c5e04f6bd16b1ea4acd23796ec4e44a/design_files/ASL2112.brd)使用侧插 SM02B，J2.1 接地，J2.2 接充电输出。A4 采用同系列顶插 BM02B，靠白点的 1 脚 (20.48, 5.515) 为 CELL_N，2 脚 (19.48, 5.515) 为 PACK_P。**没有反接保护，先用转接夹具实测插头电压和线序**。插合高度、线束和外壳干涉未纳入 STEP。不要按线色猜测。
- J2 以 KiCad 9 官方 Connector_JST 库的 `JST_SH_BM02B-SRSS-TB_1x02-1MP_P1.00mm_Vertical` 为依据，© KiCad Community，[CC BY-SA 4.0 及 KiCad 例外条款](https://www.kicad.org/libraries/license/)。触点 0.60 × 1.55、间距 1.00，固定脚 1.20 × 1.80、中心跨距 3.60，固定脚不接电。安装边界按壳体和触点分段，需检查靠近 DS1 第 7 脚处焊锡高度和插拔空间。

## J1 焊盘可保留，需验证板厂和装配能力

[讯普 TYPEC-303-ACP16 Rev A，第 1、2 页](https://github.com/SCADYS-IO/docs.scadys.io/blob/760e35ab64851a1cc4c65d70fb29c750a381d7c1/static/assets/datasheets/mdd500-v0.2/TYPEC-303-ACP16.pdf)。按安装面检查并考虑背面旋转。两行各 8 个触点，焊盘 0.30 × 0.87，行中心位于 ±0.865。外脚中心跨距 5.50，中间 6 脚节距 0.50。A5、B5 各自接 CC1、CC2，四个 VBUS、四个地脚和接地壳脚符合仅供电接法。壳脚中心距 4.80 × 4.30，四个 0.85 × 0.60 镀通槽配 1.35 × 1.10 焊盘。定位孔为直径 0.52 的圆孔及 0.72 × 0.52 非金属化槽，中心距 7.50。要求板厂确认短槽、镀后孔宽及定位公差。

板厚 0.80 ± 0.10。按图纸两位小数一般公差 ±0.20 估算，壳脚长 0.95，端部相对板面最短可能内缩 0.15，最长可能外露 0.45。四个焊点都处于 DS1 的投影内。先装 J1 检查填锡、壳脚高度及正反插供电，再测板翘与 DS1 底部凸起，确认 0.80 绝缘垫条的最小余量。简化 3D 未计焊锡、插头及贴装盖。
