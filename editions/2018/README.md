# 2018　飞龙绣球

[← 返回图鉴](../../README.md)　[历届文件索引](../README.md)　[‹ 2017](../2017/README.md)　[2019 ›](../2019/README.md)

<img src="logo.png" align="right" width="180" alt="ROBOCON 2018 标志">

第 17 届　·　Ném Còn　·　越南 · 宁平

一台机器人传球，另一台将绣球抛过高环。金色绣球穿过金环后还须落入金杯。

**[中国赛](rules/zh/2018-China-Rulebook.pdf)**　·　**[English rules](rules/en/2018-VTV-Rulebook-Oct.pdf)**　·　[场地图](drawings/abu/2018-VTV-Figure-1.2.pdf)　·　[全部图纸](drawings/README.md)　·　[下载 Blender 模型](https://raw.githubusercontent.com/Sonder4/Robocon02-27/main/editions/2018/model/ROBOCON-2018.blend)　·　[MuJoCo MJCF](../../mjcf/2018/)

[![2018 年飞龙绣球比赛场地全景](views/preview.jpg)](views/overview.jpg)

[全景大图](views/overview.jpg)　·　[正俯视](views/plan.jpg)　·　[高环与金杯](views/detail.jpg)　·　[无光照色值图](views/colors.png)　·　[A3 矢量复建图](drawings/2018-model-plan.pdf)

## 比赛规则

| 语言 | 版本 | 文件 | 来源 |
| --- | --- | --- | --- |
| 中文 | **中国赛《飞龙绣球》** | [PDF · 12 页](rules/zh/2018-China-Rulebook.pdf) | [赛事附件](https://27794517.s21i.faiusr.com/61/1/ABUIABA9GAAg2va4nQYo5oCA5Qc.pdf) |
| English | **VTV · 2017 年 10 月更新版** | [PDF · 15 页](rules/en/2018-VTV-Rulebook-Oct.pdf) | [网页存档](https://web.archive.org/web/20171013082137id_/http://aburobocon2018.vtv.vn:80/upload/Rulebook_ABURBC2018.pdf) |
| English | ABU · Ném Còn | [PDF · 14 页](rules/en/2018-ABU-Rulebook.pdf) | [转存副本](https://robu-prod-media.s3.ap-south-1.amazonaws.com/uploads/2017/07/aburobocon2018-rule-book-1.pdf) |
| English | VTV · 9 月存档版 | [PDF · 14 页](rules/en/2018-VTV-Rulebook-Sep.pdf) | [网页存档](https://web.archive.org/web/20170918024844id_/http://aburobocon2018.vtv.vn:80/upload/aburobocon2018-rule-book.pdf) |
| ไทย | TPA 泰国赛及附图 | [PDF · 24 页](rules/th/2018-TPA-Rules.pdf) | [TPA](https://www.tpa.or.th/robot/files/2018/tparobot-25-rules.pdf) |

## 修订与答疑

| 语言 | 版本 | 文件 | 来源 |
| --- | --- | --- | --- |
| English | FAQ · 2 月 | [PDF · 37 页](updates/en/2018-VTV-FAQ-Feb.pdf) | [网页存档](https://web.archive.org/web/20180417092928id_/http://aburobocon2018.vtv.vn:80/upload/ABU_Robocon_2018_FAQ_Update_2018_2_10.pdf) |
| English | FAQ · 7 月 | [PDF · 38 页](updates/en/2018-VTV-FAQ-Jul.pdf) | [网页存档](https://web.archive.org/web/20180827204402id_/http://aburobocon2018.vtv.vn:80/upload/ABU_Robocon_2018_FAQ_Update_2018_7_22.pdf) |
| English | FAQ · 3 月 | [PDF · 36 页](updates/en/2018-VTV-FAQ-Mar.pdf) | [网页存档](https://web.archive.org/web/20180712150647id_/http://aburobocon2018.vtv.vn:80/upload/ABU_Robocon_2018_FAQ_Update_2018_3_13.pdf) |
| English | FAQ · 11 月 | [PDF · 9 页](updates/en/2018-VTV-FAQ-Nov.pdf) | [网页存档](https://web.archive.org/web/20171116032105id_/http://aburobocon2018.vtv.vn:80/upload/ABU_Robocon_2018_FAQ.pdf) |

图 1.7 的阅读副本保留原图和页序，去掉了自动全屏、定时切页及演示脚本。

## 场地复建

[ROBOCON-2018.blend](model/ROBOCON-2018.blend)　·　[图纸清单](drawings/README.md)　·　[材质色号](model/palette.csv)

| 项目 | 说明 |
| --- | --- |
| 采用版本 | ABU 宁平 · 飞龙绣球 |
| 主要尺寸 | 14000 × 14000，双侧环轴距 3260，杯距中线 3700。环内径 800，台下基准至环底 2000 / 3000，金杯直径 1200 mm。 |
| 世界坐标 | 场地中心，+X 向右，+Y 向上，Z=0 为基准地面。1 Blender 单位 = 1 m。 |
| 建模依据 | 2018-VTV-Rulebook-Oct §2.5、VTV-Figure-1.1 至 1.7 及 Appendix 第 9、10 页。 |
| 材质依据 | VTV Appendix 第 7、8 页表 1 及图 1.1。蓝投掷区原表写 7738 C 且标深绿，按图 1.1 对称深绿和红区 7742 C。3315 C 对应的青色按图 1.1 近似。 |
| 估算与简化 | 以图 1.4 侧视中的平台底为挂环高程基准，台厚 100 mm。球架为规则允许范围内的一种排列，绣球按直径 120、含彩带的示意形态。 |

越南主办方图组齐备。中国赛单独图册和可编辑工程图尚未收录。

### 高环与金杯

[![2018 局部 · 高环与金杯](views/detail.jpg)](views/detail.jpg)

<details>
<summary>展开俯视对照 · 正常光照与无光照材质</summary>

| 正俯视 | 色值图 |
| :---: | :---: |
| [![正俯视](views/plan.jpg)](views/plan.jpg) | [![材质基色](views/colors.png)](views/colors.png) |

</details>

## 资料来源

[中国赛当年专题存档](https://web.archive.org/web/20260907224701/http://www.cnrobocon.net/h-col-163.html) · [中国 ROBOCON 官网](https://www.robocon.org.cn/) · [文件与来源](../../SOURCES.csv)

[模型与资料署名](../../CREDITS.md)　·　[逐届缺项](../../atlas/README.md)　·　[全 26 届 Blender 合辑](../../ROBOCON-2002-2027.blend)
