# 2026　武林探秘

[← 返回图鉴](../../README.md)　[历届文件索引](../README.md)　[‹ 2025](../2025/README.md)　[2027 ›](../2027/README.md)

<img src="logo.png" align="right" width="180" alt="ROBOCON 2026 标志">

第 25 届　·　Kung Fu Quest　·　中国 · 香港

机器人组装兵器、穿越高低相间的梅林，收集武林秘籍并在九宫格排阵。中国赛模型采用规则 V6、图册 V3。

**[中国赛 V6](rules/zh/2026-China-Rulebook-V6.pdf)**　·　**[English rules](rules/en/2026-ABU-Rulebook.pdf)**　·　[图册 V3](drawings/cn/2026-China-Field-V3.pdf)　·　[全部图纸](drawings/README.md)　·　[下载 Blender 模型](https://raw.githubusercontent.com/Sonder4/Robocon02-27/main/editions/2026/model/ROBOCON-2026.blend)　·　[MuJoCo MJCF](../../mjcf/2026/)

[![2026 年武林探秘比赛场地全景](views/preview.jpg)](views/overview.jpg)

[全景大图](views/overview.jpg)　·　[正俯视](views/plan.jpg)　·　[梅林与武林秘籍](views/detail.jpg)　·　[无光照色值图](views/colors.png)　·　[A3 矢量复建图](drawings/2026-model-plan.pdf)

## 比赛规则

| 语言 | 版本 | 文件 | 来源 |
| --- | --- | --- | --- |
| 中文 | **中国赛《武林探秘》 · V6** | [PDF · 24 页](rules/zh/2026-China-Rulebook-V6.pdf) | [赛事附件](https://30049936.s21i.faiusr.com/61/1/ABUIABA9GAAgver_0AYoncj58AQ.pdf) |
| English | **Kung Fu Quest · V1.0** | [PDF · 14 页](rules/en/2026-ABU-Rulebook.pdf) | [香港电台](https://app7.rthk.hk/special/aburobocon2026/upload_media/pdf/20251009110319_457458778.pdf) |

## 修订与答疑

| 语言 | 版本 | 文件 | 来源 |
| --- | --- | --- | --- |
| English | 国际赛答疑 · 4 月 | [PDF · 53 页](updates/en/2026-ABU-FAQ-April.pdf) | [香港电台](https://app7.rthk.hk/special/aburobocon2026/upload_media/pdf/20260409200213_1667278520.pdf) |
| English | 国际赛答疑 · 6 月 | [PDF · 59 页](updates/en/2026-ABU-FAQ-June.pdf) | [香港电台](https://app7.rthk.hk/special/aburobocon2026/upload_media/pdf/20260618170624_1219258818.pdf) |

[中国图册 V3](drawings/cn/2026-China-Field-V3.pdf) · [梅林逐格数据](model/plum-grid.csv) · [KFS 贴图原册](drawings/abu/2026-ABU-KFS-Image-V1.0.pdf) · [场地模型致谢](../../CREDITS.md)

## 场地复建

[ROBOCON-2026.blend](model/ROBOCON-2026.blend)　·　[图纸清单](drawings/README.md)　·　[材质色号](model/palette.csv)

| 项目 | 说明 |
| --- | --- |
| 采用版本 | 中国赛 · 武林探秘 · V6 / 图册 V3 |
| 主要尺寸 | 场内每侧宽 6000、长 12000，计中隔板及外围栏外包 12150 × 12100 mm。梅林每队 3 列 4 行，格边 1200，三区相对高 400。 |
| 世界坐标 | 隔板中心为 X=0，向右蓝队为正，Y 向武馆为正，Z=0 为一区、二区台面。1 Blender 单位 = 1 m。 |
| 建模依据 | 中国赛 V6 规则图 1、§2、§3.3、§4.1，V3 图册附录 1 至 19。[ConQU2026/rc2026_field](https://github.com/ConQU2026/rc2026_field/tree/f2193fb085ac611d50494ffca9806f1dcae21f50/models) 的重邮 HXC 场地 DAE、62 个 KFS OBJ 和对应纹理。另对照 [DISCOVERSE](https://github.com/discoverse-dev/ROBOCON2026/tree/f8c715cedd4fd8b4500c594d840a898c35399ce8/models) 的场景与方块。 |
| 材质依据 | 2026-China-Field-V3 第 2 页附录 1，中国赛规则 V6。国内版色表包括蓝方通道 117-175-191、红方三区 250-220-218。九宫格底座按图册原值 255-255-25。KFS 贴图来自现成模型，印刷色以原贴图为准。 |
| 估算与简化 | 将导出模型转到图纸方向。校正梅林每格边长、位置、标线与材质，按 V6 重新排箱。原导出物中的亚克力板、平台、标线、坡道和九宫格厚度按图调整。武器连接件简化。箱体花色与抽签位置为一组示例。参考上游导出的网格。 |

另收录国际赛 31 页 KFS 图样及拳、掌、枪三份 STEP。后续 FAQ 所述附录变动需与页面所列的 V1.1 分开核对。

### 梅林与武林秘籍

红蓝两侧各 12 格，单格 1 200 mm × 1 200 mm，高度分 200、400 和 600 mm。上游导出的蓝方 4、10 号格各有约 5.85 mm 的异色窄条。复建时将同高面合并，整格按对应色号着色。图与 CSV 给出编号、坐标、标高及一种开赛摆法。

[![2026 梅林位置、编号、色号与标高](views/plum-grid.png)](views/plum-grid.png)

模型中另有独立的 KFS 场景。每种队色各有 1 个 R1 样箱、15 个甲骨文字箱和 15 个小篆样箱，共 62 个。主场景的假箱每只使用 6 个不同的小篆字。两队各放置 3 个 R1、4 个 R2 和 1 个假箱。

[![62 种源箱体](views/kfs.png)](views/kfs.png)

### 梅林与武林秘籍

[![2026 局部 · 梅林与武林秘籍](views/detail.jpg)](views/detail.jpg)

<details>
<summary>展开俯视对照 · 正常光照与无光照材质</summary>

| 正俯视 | 色值图 |
| :---: | :---: |
| [![正俯视](views/plan.jpg)](views/plan.jpg) | [![材质基色](views/colors.png)](views/colors.png) |

</details>

## 资料来源

[中国赛 V6 公告](https://www.robocon.org.cn/sys-nd/86.html) · [香港电台 · 图纸和 STEP](https://app7.rthk.hk/special/aburobocon2026/tech.php) · [国际赛答疑](https://app7.rthk.hk/special/aburobocon2026/faq.php) · [中国 ROBOCON 官网](https://www.robocon.org.cn/) · [文件与来源](../../SOURCES.csv)

[模型与资料署名](../../CREDITS.md)　·　[逐届缺项](../../atlas/README.md)　·　[全 26 届 Blender 合辑](../../ROBOCON-2002-2027.blend)
