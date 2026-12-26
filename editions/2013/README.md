# 2013　绿化星球

[← 返回图鉴](../../README.md)　[历届文件索引](../README.md)　[‹ 2012](../2012/README.md)　[2014 ›](../2014/README.md)

<img src="logo.png" align="right" width="180" alt="ROBOCON 2013 标志">

第 12 届　·　The Green Planet　·　越南 · 岘港

手动与自动机器人把树叶带到地球的南、北半球。完成种植任务后，自动机器人把花蕾送往月球。

**[中国赛](rules/zh/2013-China-Selection-20121108.pdf)**　·　**[English rules](rules/en/2013-ABU-Rulebook-English-VTV.pdf)**　·　[场地图](drawings/abu/2013-ABU-Field-Colors-pp17-25.pdf)　·　[全部图纸](drawings/README.md)　·　[下载 Blender 模型](https://raw.githubusercontent.com/Sonder4/Robocon02-27/main/editions/2013/model/ROBOCON-2013.blend)　·　[MuJoCo MJCF](../../mjcf/2013/)

[![2013 年绿化星球比赛场地全景](views/preview.jpg)](views/overview.jpg)

[全景大图](views/overview.jpg)　·　[正俯视](views/plan.jpg)　·　[绿色植叶区](views/detail.jpg)　·　[无光照色值图](views/colors.png)　·　[A3 矢量复建图](drawings/2013-model-plan.pdf)

## 比赛规则

| 语言 | 版本 | 文件 | 来源 |
| --- | --- | --- | --- |
| 中文 | **国内选拔规则 · 2012-11-08** | [PDF · 11 页](rules/zh/2013-China-Selection-20121108.pdf) | 历史资料包 |
| English | **VTV 国际版 · 含附图与颜色表** | [PDF · 26 页](rules/en/2013-ABU-Rulebook-English-VTV.pdf) | [网页存档](https://web.archive.org/web/20130820002043id_/http://aburobocon2013.vtv.gov.vn/pic/files/dowload634806638404188086.pdf) |
| 中文 | 国内选拔规则 · 旧站稿 | [PDF · 11 页](rules/zh/2013-China-Archive.pdf) / [DOC](rules/zh/2013-China-Archive.doc) | [赛事附件](https://download.s21i.faiusr.com/27794517/0/1/ABUIABBAGAAg_r6ZngYoua3orQY.doc?f=2013%E4%B8%BB%E9%A2%98%E4%B8%8E%E8%A7%84%E5%88%99.doc&v=1673944954) |
| 中文 | 国内选拔规则 · 早期稿 A | [PDF · 11 页](rules/zh/2013-China-Selection-A.pdf) / [DOC](rules/zh/2013-China-Selection-A.doc) | 历史资料包 |
| 中文 | 国内选拔规则 · 早期稿 B | [PDF · 11 页](rules/zh/2013-China-Selection-B.pdf) / [DOC](rules/zh/2013-China-Selection-B.doc) | 历史资料包 |
| English | ABU 英文规则 · 另一存档版 | [PDF · 26 页 · 11.5 MiB](rules/en/2013-ABU-Rulebook-Archive.pdf) / [下载](https://raw.githubusercontent.com/Sonder4/Robocon02-27/main/editions/2013/rules/en/2013-ABU-Rulebook-Archive.pdf) | 历史资料包 |
| Tiếng Việt | 越南语规则 | [PDF · 14 页](rules/vi/2013-Vietnamese-Rulebook.pdf) | [网页存档](https://web.archive.org/web/20260811023346id_/https://www.haui.edu.vn/media/22/uftai-ve-tai-day22990.pdf) |

同一行的 PDF 供在线查看。若换行或图文位置与早期 Word 文件有出入，请对照同一行的 DOC 原件。

## 修订与答疑

| 语言 | 版本 | 文件 | 来源 |
| --- | --- | --- | --- |
| 中文 | 中国赛第 1 期答疑 · 2012-12-17 | [PDF · 8 页](updates/zh/2013-China-FAQ1-20121217.pdf) | 历史资料包 |
| 中文 | 中文讲解幻灯片 · 魏基栋译 | [PDF · 26 页](updates/zh/2013-Chinese-Slides.pdf) / [PPT](updates/zh/2013-Chinese-Slides.ppt) | 历史资料包 |

[树冠轮廓坐标](model/tree.csv)取自规则附图的曲线路径，按地球直径 8 500 mm 校准。

## 场地复建

[ROBOCON-2013.blend](model/ROBOCON-2013.blend)　·　[图纸清单](drawings/README.md)　·　[材质色号](model/palette.csv)

| 项目 | 说明 |
| --- | --- |
| 采用版本 | ABU 岘港 · 绿化星球 |
| 主要尺寸 | 以图 3 的地球直径 8500、两侧各 3450、削角端 3015 定位。外场轴向跨度 15400，月台顶面 1500 mm。 |
| 世界坐标 | 场地中心，+X 向右，+Y 向上，Z=0 为基准地面。1 Blender 单位 = 1 m。 |
| 建模依据 | 2013-ABU-Rulebook-English-VTV §2，图册摘页第 2 至 5 页。[tree.csv](model/tree.csv) 从同册第 3 页树冠轮廓贝塞尔路径采样，按地球直径校准。 |
| 材质依据 | VTV 英文规则 PDF 17 页 Appendix 1。色表同时列出 ACI 和 RGB。叶块顶底为深绿，周面为队色。 |
| 估算与简化 | 正文 13 m 方场与图中转角及端部尺寸有取整差异，以图中距地球边缘标注为准。纬线用相应圆弧近似。花蕾由队伍自行设计，保留其放置区。 |

有颜色表与国际赛工程图。中国赛独立图册和可编辑 CAD 尚未收录。

### 绿色植叶区

[![2013 局部 · 绿色植叶区](views/detail.jpg)](views/detail.jpg)

<details>
<summary>展开俯视对照 · 正常光照与无光照材质</summary>

| 正俯视 | 色值图 |
| :---: | :---: |
| [![正俯视](views/plan.jpg)](views/plan.jpg) | [![材质基色](views/colors.png)](views/colors.png) |

</details>

## 资料来源

[中国赛当年专题存档](https://web.archive.org/web/20260907224659/http://www.cnrobocon.net/h-col-158.html) · [中国 ROBOCON 官网](https://www.robocon.org.cn/) · [文件与来源](../../SOURCES.csv)

[模型与资料署名](../../CREDITS.md)　·　[逐届缺项](../../atlas/README.md)　·　[全 26 届 Blender 合辑](../../ROBOCON-2002-2027.blend)
