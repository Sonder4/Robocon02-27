# 2002　富士山之巅

[← 返回图鉴](../../README.md)　[历届文件索引](../README.md)　[2003 ›](../2003/README.md)

<img src="logo.png" align="right" width="180" alt="ROBOCON 2002 标志">

第 01 届　·　Reach for the Top of Mt. Fuji　·　日本 · 东京　·　中国赛《抢攀珠穆朗玛峰》

将沙滩球投入山顶、山腰和山麓的 17 个圆筒。占据含山顶筒的五筒对角线可实现 REACH，决赛阶段另有球数要求。

**[国际规则中译](rules/zh/2002-ABU-zh-reference.pdf)**　·　**[English rules](rules/en/2002-ABU-Rulebook.pdf)**　·　[复建图](drawings/2002-model-plan.pdf)　·　[全部图纸](drawings/README.md)　·　[下载 Blender 模型](https://raw.githubusercontent.com/Sonder4/Robocon02-27/main/editions/2002/model/ROBOCON-2002.blend)　·　[MuJoCo MJCF](../../mjcf/2002/)

[![2002 年富士山之巅比赛场地全景](views/preview.jpg)](views/overview.jpg)

[全景大图](views/overview.jpg)　·　[正俯视](views/plan.jpg)　·　[中央投球筒](views/detail.jpg)　·　[无光照色值图](views/colors.png)　·　[A3 矢量复建图](drawings/2002-model-plan.pdf)

## 比赛规则

| 语言 | 版本 | 文件 | 来源 |
| --- | --- | --- | --- |
| 中文 | **国际赛规则 · 非官方中文参考译本** | [PDF · 4 页](rules/zh/2002-ABU-zh-reference.pdf) | 据本届原文 |
| English | **ABU · Reach for the Top of Mt. Fuji** | [PDF · 6 页](rules/en/2002-ABU-Rulebook.pdf) | [网页存档](https://web.archive.org/web/20260919232314id_/https://ailab.space/wp-content/uploads/abu-robocon/rule2002.pdf) |

中文参考译本由本仓库据英文国际赛规则翻译、重排。中国赛当年的完整中文规则暂无原件，版本差异请以历史专题和赛事方资料为准。

[17 个投球筒的相对坐标](model/tubes.csv) · [复建尺寸和推算过程](#场地复建)

## 场地复建

[ROBOCON-2002.blend](model/ROBOCON-2002.blend)　·　[图纸清单](drawings/README.md)　·　[材质色号](model/palette.csv)

| 项目 | 说明 |
| --- | --- |
| 采用版本 | ABU 东京 · 富士山 |
| 主要尺寸 | 场内净尺寸 19800 × 19800 mm，白线中心距 900 mm |
| 世界坐标 | 山顶筒轴线为原点，+X 向蓝队，+Y 向启动区，场内中心位于 (0, 900) mm。1 Blender 单位 = 1 m。 |
| 建模依据 | 国际赛规则 §1、规则动画。中国赛旧站记载的 19.8 m 作为外场内沿间距，白线中心距 900 mm 取自视频比例估算。 |
| 材质依据 | ABU Rulebook §1 和规则视频 00:02、00:07。正文给出白线、深绿色禁入区。筒、场地和队色按视频参考。 |
| 估算与简化 | 富士区围栏、筒壁厚度、启动区及储球架位置参考规则动画估算。平面图非原始施工图。 |

英文规则正文没有附图。场内 19.8 m 取自中国赛历史资料，900 mm 格距据动画估算。缺原版尺寸总图及储球架详图。

中国赛历史专题给出 19.8 m × 19.8 m。模型以围挡内沿计，中心筒轴线为原点。规则动画 00:07 的透视校正结果中，11 条白线形成的 10 个间隔合计约占全宽 45.7%。用 `19.8 × 0.457 ÷ 10` 得到约 0.905 m，复建取中心距 900 mm。白线宽 30 mm，格内净宽 870 mm。这是影像估计值。

### 中央投球筒

[![2002 局部 · 中央投球筒](views/detail.jpg)](views/detail.jpg)

<details>
<summary>展开俯视对照 · 正常光照与无光照材质</summary>

| 正俯视 | 色值图 |
| :---: | :---: |
| [![正俯视](views/plan.jpg)](views/plan.jpg) | [![材质基色](views/colors.png)](views/colors.png) |

</details>

## 资料来源

[中国赛当年专题存档](https://web.archive.org/web/20260907224655/http://www.cnrobocon.net/h-col-146.html) · [中国 ROBOCON 官网](https://www.robocon.org.cn/) · [文件与来源](../../SOURCES.csv)

[模型与资料署名](../../CREDITS.md)　·　[逐届缺项](../../atlas/README.md)　·　[全 26 届 Blender 合辑](../../ROBOCON-2002-2027.blend)
