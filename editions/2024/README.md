# 2024　颗粒归仓

[← 返回图鉴](../../README.md)　[历届文件索引](../README.md)　[‹ 2023](../2023/README.md)　[2025 ›](../2025/README.md)

<img src="logo.png" align="right" width="180" alt="ROBOCON 2024 标志">

第 23 届　·　Harvest Day　·　越南 · 广宁

两台机器人分工育秧、插秧和收获。比赛场地沿坡道逐级升高，末端是储存稻谷的谷仓。

**[中国赛 V4](rules/zh/2024-China-Rulebook-V4.pdf)**　·　**[English rules](rules/en/2024-ABU-Rulebook.pdf)**　·　[场地图](drawings/abu/2024-VTV-Field-Master-Plan.pdf)　·　[全部图纸](drawings/README.md)　·　[下载 Blender 模型](https://raw.githubusercontent.com/Sonder4/Robocon02-27/main/editions/2024/model/ROBOCON-2024.blend)　·　[MuJoCo MJCF](../../mjcf/2024/)

[![2024 年颗粒归仓比赛场地全景](views/preview.jpg)](views/overview.jpg)

[全景大图](views/overview.jpg)　·　[正俯视](views/plan.jpg)　·　[分层农田与谷仓](views/detail.jpg)　·　[无光照色值图](views/colors.png)　·　[A3 矢量复建图](drawings/2024-model-plan.pdf)

## 比赛规则

| 语言 | 版本 | 文件 | 来源 |
| --- | --- | --- | --- |
| 中文 | **中国赛《颗粒归仓》 · V4** | [PDF · 13 页](rules/zh/2024-China-Rulebook-V4.pdf) | [赛事附件](https://27794517.s21i.faiusr.com/61/1/ABUIABA9GAAgq-bUrgYovrHIywM.pdf) |
| English | **ABU · Harvest Day** | [PDF · 16 页](rules/en/2024-ABU-Rulebook.pdf) | [TPA](https://www.tpa.or.th/robot/files/2024/ABU-Robocon-2024-Rulebook.pdf) |

## 场地复建

[ROBOCON-2024.blend](model/ROBOCON-2024.blend)　·　[图纸清单](drawings/README.md)　·　[材质色号](model/palette.csv)

| 项目 | 说明 |
| --- | --- |
| 采用版本 | ABU 广宁 · Harvest Day |
| 主要尺寸 | 外围 12100 × 12100，内场 12000 × 12000，三区各纵深 4000。主面标高 0 / 100 / 200，坡度 10%。谷仓直径 250，仓口距区三台面 525 mm。 |
| 世界坐标 | 场地中心，+X 向右，+Y 向上，Z=0 为基准地面。1 Blender 单位 = 1 m。 |
| 建模依据 | VTV Field-Master-Plan、Field-Side-View、Field-Side-View-1、Team-Game-Field、Appendix 2.1 和国际规则 §2、§3。 |
| 材质依据 | VTV Field-Zone-Colors 独立 RGB 色卡、Field-Pantone 分区图、Appendix 2.1。附录表将蓝方起点也列为 1787 C，三区写黄色 7742 C。按独立分区图与 RGB 色卡取 2727 C 和 122 C。水域标注 422 C 与色块冲突，按独立色卡淡蓝 2975 C。稻谷与空谷的 CMYK 另见附录 2.1，屏幕以分区色卡为准。 |
| 估算与简化 | 采用开场示例排列，仓内留空。收获区球位直径 120、凹深 20，秧苗架孔径 90。秧叶曲线、池栏高度和绒布表面作近似。 |

收录 VTV 的总图、两幅侧视、单队图、色表和附录 2.0、2.1。未取得越南原始 CAD 或中国赛独立图册。

### 分层农田与谷仓

[![2024 局部 · 分层农田与谷仓](views/detail.jpg)](views/detail.jpg)

<details>
<summary>展开俯视对照 · 正常光照与无光照材质</summary>

| 正俯视 | 色值图 |
| :---: | :---: |
| [![正俯视](views/plan.jpg)](views/plan.jpg) | [![材质基色](views/colors.png)](views/colors.png) |

</details>

## 资料来源

[中国 ROBOCON 官网](https://www.robocon.org.cn/) · [文件与来源](../../SOURCES.csv)

[模型与资料署名](../../CREDITS.md)　·　[逐届缺项](../../atlas/README.md)　·　[全 26 届 Blender 合辑](../../ROBOCON-2002-2027.blend)
