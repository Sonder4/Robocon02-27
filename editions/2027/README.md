# 2027　女娲补天

[← 返回图鉴](../../README.md)　[历届文件索引](../README.md)　[‹ 2026](../2026/README.md)

<img src="logo.png" align="right" width="180" alt="ROBOCON 2027 标志">

第 26 届　·　The Pursuit of Mustika Nusantara　·　印尼 · 梭罗

运输机器人与建造机器人交接大地积木，逐层建塔并安放宝珠。国际赛 V1.1 第 9.1.2 条规定不提前结束，最终以计时归零时的得分判胜。

**[中国赛 V4](rules/zh/2027-China-Rulebook-V4.pdf)**　·　**[English rules](rules/en/2027-ABU-Rulebook.pdf)**　·　[附录 V1.1](drawings/abu/2027-ABU-Field-and-Objects-V1.1.pdf)　·　[全部图纸](drawings/README.md)　·　[下载 Blender 模型](https://raw.githubusercontent.com/Sonder4/Robocon02-27/main/editions/2027/model/ROBOCON-2027.blend)　·　[MuJoCo MJCF](../../mjcf/2027/)

[![2027 年女娲补天比赛场地全景](views/preview.jpg)](views/overview.jpg)

[全景大图](views/overview.jpg)　·　[正俯视](views/plan.jpg)　·　[平台、过渡带与中央柱](views/detail.jpg)　·　[无光照色值图](views/colors.png)　·　[A3 矢量复建图](drawings/2027-model-plan.pdf)

## 比赛规则

| 语言 | 版本 | 文件 | 来源 |
| --- | --- | --- | --- |
| 中文 | **中国赛《女娲补天》 · V4** | [PDF · 34 页](rules/zh/2027-China-Rulebook-V4.pdf) | [赛事附件](https://30049936.s21i.faiusr.com/61/1/ABUIABA9GAAg4uuc2QYorIuL5QQ.pdf) |
| English | **The Pursuit of Mustika Nusantara · V1.1** | [PDF · 31 页](rules/en/2027-ABU-Rulebook.pdf) | [印尼官网](https://aburobocon2027.id/wp-content/uploads/2026/10/ABU_Robocon_2027_Rulebook_V1.1.pdf) |

## 修订与答疑

| 语言 | 版本 | 文件 | 来源 |
| --- | --- | --- | --- |
| English | 国际赛 FAQ V1.0 · 2026 年 12 月 | [PDF · 12 页](updates/en/2027-ABU-FAQ-V1.0.pdf) | [印尼官网](https://aburobocon2027.id/wp-content/uploads/2026/12/ABU-Robocon-2027-FAQ-Version-1.0-1.pdf) |
| English | V1.1 修订对照版 · Redline | [PDF · 35 页](updates/en/2027-ABU-Redline-V1.1.pdf) | [印尼官网](https://aburobocon2027.id/wp-content/uploads/2026/10/ABU_Robocon_2027_Rulebook_V1.1_Redline.pdf) |

[中国赛 V4 尺寸摘页](drawings/cn/2027-China-Field-V4-Extract.pdf) · [国际赛 V1.1 修订对照](updates/en/2027-ABU-Redline-V1.1.pdf) · [国际赛 FAQ](updates/en/2027-ABU-FAQ-V1.0.pdf) · [场地模型致谢](../../CREDITS.md)

## 场地复建

[ROBOCON-2027.blend](model/ROBOCON-2027.blend)　·　[图纸清单](drawings/README.md)　·　[材质色号](model/palette.csv)

| 项目 | 说明 |
| --- | --- |
| 采用版本 | ABU 梭罗 · The Pursuit of Mustika Nusantara V1.1 |
| 主要尺寸 | 净场 11000 × 11000。L1 外包 6000、标高 600。L2 外包 3000、标高 900。两柱顶标高 500 和 1700 mm。 |
| 世界坐标 | 场地中心，+X 向右，+Y 向上，Z=0 为基准地面。1 Blender 单位 = 1 m。 |
| 建模依据 | 国际规则 V1.1 §2、§4.1.3 至 4.1.5、图 4、附录 3.1 至 3.10。复用 [heartpain-kong/rc2027_field](https://github.com/heartpain-kong/rc2027_field/tree/ef30cc22d50904a23f41d2c52b0d23909da9bbbe) 的 XML 位姿和 OBJ。[MIT 许可](../../licenses/rc2027_field-MIT.txt)。 |
| 材质依据 | 2027-ABU-Rulebook V1.1 第 30 至 31 页 §14。固定设施按 RGB 表，宝珠排球配色参考原表列出的两种专色。 |
| 估算与简化 | 按 V1.1 修订上游的 L1 护栏、中隔、建造点、共享区、重试区和天空块格距，调整第 4、8 块朝向，取消旧 L2 台阶。大地块改为每侧储存区内 5 × 2 × 2 摆法，宝珠改为直径 210。积木颜色按图示近似，排球面板为配色示意。 |

国际赛收录附录、修订对照版和 FAQ 1.0。国内规则 V4 自带尺寸页，另有摘页。未收录国内可编辑装配工程。

模型采用 ABU V1.1。两侧各有 20 个大地积木，地面共享区有 12 个天空积木，宝珠按直径 210 mm 示意。国际赛规则第 8.5.1 条将安放宝珠计为 250 分。中国赛《女娲补天》中的道具名称、配色和判定请查中文 V4。

### 平台、过渡带与中央柱

[![2027 局部 · 平台、过渡带与中央柱](views/detail.jpg)](views/detail.jpg)

<details>
<summary>展开俯视对照 · 正常光照与无光照材质</summary>

| 正俯视 | 色值图 |
| :---: | :---: |
| [![正俯视](views/plan.jpg)](views/plan.jpg) | [![材质基色](views/colors.png)](views/colors.png) |

</details>

## 资料来源

[中国赛 V4 公告](https://www.robocon.org.cn/sys-nd/142.html) · [印尼组委会 · 规则与附录](https://aburobocon2027.id/rulebook/) · [国际赛答疑](https://aburobocon2027.id/faq/) · [中国 ROBOCON 官网](https://www.robocon.org.cn/) · [文件与来源](../../SOURCES.csv)

[模型与资料署名](../../CREDITS.md)　·　[逐届缺项](../../atlas/README.md)　·　[全 26 届 Blender 合辑](../../ROBOCON-2002-2027.blend)
