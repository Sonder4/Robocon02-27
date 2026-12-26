# 2015　羽球双雄

[← 返回图鉴](../../README.md)　[历届文件索引](../README.md)　[‹ 2014](../2014/README.md)　[2016 ›](../2016/README.md)

<img src="logo.png" align="right" width="180" alt="ROBOCON 2015 标志">

第 14 届　·　Robominton　·　印尼 · 日惹

两台机器人搭档参加羽毛球双打。除了球场边界和发球区，模型还表现了网顶从两侧向中央下垂的高度差。

**[中国赛](rules/zh/2015-China-Rulebook.pdf)**　·　**[English rules](rules/en/2015-ABU-Rulebook.pdf)**　·　[场地图](drawings/abu/2015-ABU-Field-pp11-22.pdf)　·　[全部图纸](drawings/README.md)　·　[下载 Blender 模型](https://raw.githubusercontent.com/Sonder4/Robocon02-27/main/editions/2015/model/ROBOCON-2015.blend)　·　[MuJoCo MJCF](../../mjcf/2015/)

[![2015 年羽球双雄比赛场地全景](views/preview.jpg)](views/overview.jpg)

[全景大图](views/overview.jpg)　·　[正俯视](views/plan.jpg)　·　[双打界线与球网](views/detail.jpg)　·　[无光照色值图](views/colors.png)　·　[A3 矢量复建图](drawings/2015-model-plan.pdf)

## 比赛规则

| 语言 | 版本 | 文件 | 来源 |
| --- | --- | --- | --- |
| 中文 | **中国赛《羽球双雄》** | [PDF · 12 页](rules/zh/2015-China-Rulebook.pdf) | [赛事附件](https://27794517.s21i.faiusr.com/61/1/ABUIABA9GAAg0-O4nQYo6dvr_QE.pdf) |
| English | **ABU · Robominton** | [PDF · 22 页](rules/en/2015-ABU-Rulebook.pdf) | [网页存档](https://web.archive.org/web/20150829195544id_/http://robocon.tvri.co.id:80/download/ABU_Robocon_Theme_and_Rules.pdf) |
| ไทย | TPA 泰国赛 | [PDF · 8 页](rules/th/2015-Thailand-TPA-Rulebook.pdf) | [TPA](https://www.tpa.or.th/robot/files/2015/ABU2558rule.pdf) |

球网中段和边线高度依正文 §5.2 建模。查阅赛事图纸时请留意末页的标高差异。

## 场地复建

[ROBOCON-2015.blend](model/ROBOCON-2015.blend)　·　[图纸清单](drawings/README.md)　·　[材质色号](model/palette.csv)

| 项目 | 说明 |
| --- | --- |
| 采用版本 | ABU 日惹 · Robominton |
| 主要尺寸 | 外场 16400 × 8500，双打界 13400 × 6100，白线 40。网中央高 1524，边线处 1550 mm。 |
| 世界坐标 | 场地中心，+X 向右，+Y 向上，Z=0 为基准地面。1 Blender 单位 = 1 m。 |
| 建模依据 | 2015-ABU-Rulebook §5、色表和 PDF 13 至 22 页。Part 2 与 Part 4 确定黄色发球落点区。 |
| 材质依据 | ABU Rulebook PDF 11、13 页。对照发球区、双打区、场外灰区及围栏。 |
| 估算与简化 | 网高采用正文 §5.2，附图 22 网高标注与正文有差异。网面按抛物线下垂，网眼约 19 mm，拉紧机构与网柱支脚简化。场地长轴沿 X。 |

附图和材料色表已单独摘出。球网高度按正文第 5.2 条，图纸末页与正文有差异。

### 双打界线与球网

[![2015 局部 · 双打界线与球网](views/detail.jpg)](views/detail.jpg)

<details>
<summary>展开俯视对照 · 正常光照与无光照材质</summary>

| 正俯视 | 色值图 |
| :---: | :---: |
| [![正俯视](views/plan.jpg)](views/plan.jpg) | [![材质基色](views/colors.png)](views/colors.png) |

</details>

## 资料来源

[中国赛当年专题存档](https://web.archive.org/web/20260907224700/http://www.cnrobocon.net/h-col-160.html) · [中国 ROBOCON 官网](https://www.robocon.org.cn/) · [文件与来源](../../SOURCES.csv)

[模型与资料署名](../../CREDITS.md)　·　[逐届缺项](../../atlas/README.md)　·　[全 26 届 Blender 合辑](../../ROBOCON-2002-2027.blend)
