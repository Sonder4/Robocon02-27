# 资料来源与模型致谢

[返回图鉴](README.md) · [中国 ROBOCON 官网](https://www.robocon.org.cn/) · [赛事规则专栏](https://www.robocon.org.cn/sys-nr/?g=3) · [原文与整理记录](SOURCES.csv)

本项目是独立的赛事资料整理与场地复建。感谢 ABU、各地主办及承办单位、全国大学生机器人大赛组委会和保存历年资料的参赛队。比赛设计、规则、图纸、标识和第三方资产分别归原权利人。仓库没有给这些材料统一指定开源许可证。

整理与发布：**南昌大学机器人队（NCURoboteam）**。队徽归该队所有。

## 2026　武林探秘

**感谢重庆邮电大学 HXC 战队与 [ConQU2026/rc2026_field](https://github.com/ConQU2026/rc2026_field)。** 上游说明记载了 HXC 战队提供的 Blender 场地，以及导出至 Gazebo Classic 并制作 KFS 的过程。

- **使用的材料**　[固定版本 f2193fb 的 models 目录](https://github.com/ConQU2026/rc2026_field/tree/f2193fb085ac611d50494ffca9806f1dcae21f50/models)内的场地 DAE、62 个 KFS 的 OBJ 网格及纹理。另以 [discoverse-dev/ROBOCON2026 · f8c715c](https://github.com/discoverse-dev/ROBOCON2026/tree/f8c715cedd4fd8b4500c594d840a898c35399ce8/models) 交叉核对场景和方块。
- **本仓库的修改**　依据[中国赛规则 V6](editions/2026/rules/zh/2026-China-Rulebook-V6.pdf)和[图册 V3](editions/2026/drawings/cn/2026-China-Field-V3.pdf)校正坐标、梅林尺寸及色号、平台、坡道、护板和九宫格。重新排列示例箱位，并把 62 种源箱收入单独场景。蓝方第 4、10 格的色带问题详见[逐格记录](editions/2026/model/plum-grid.csv)。
- **许可记录**　该提交的 [README](https://github.com/ConQU2026/rc2026_field/blob/f2193fb085ac611d50494ffca9806f1dcae21f50/README.md) 标明 Apache 2.0，[package.xml](https://github.com/ConQU2026/rc2026_field/blob/f2193fb085ac611d50494ffca9806f1dcae21f50/package.xml) 的许可字段仍为 TODO。随附 [Apache 2.0 文本](licenses/Apache-2.0.txt)。赛事方的图纸、图案与原始设计另有权利归属。

[中国赛规则公告](https://www.robocon.org.cn/sys-nd/86.html) · [香港电台技术资料与 STEP](https://app7.rthk.hk/special/aburobocon2026/tech.php) · [本届模型](editions/2026/README.md)

## 2027　女娲补天

**感谢 [heartpain-kong/rc2027_field](https://github.com/heartpain-kong/rc2027_field) 和 RC_LGrobot contributors。** 上游将场地整理为 MuJoCo 静态和比赛件可动场景。

- **使用的材料**　[固定版本 ef30cc2](https://github.com/heartpain-kong/rc2027_field/tree/ef30cc22d50904a23f41d2c52b0d23909da9bbbe) 的 XML 位姿与 OBJ 网格。原始模型的构建和来源见[上游说明](https://github.com/heartpain-kong/rc2027_field/blob/ef30cc22d50904a23f41d2c52b0d23909da9bbbe/README.md)。
- **本仓库的修改**　转换为独立 Blender 场景。按 [ABU V1.1](editions/2027/rules/en/2027-ABU-Rulebook.pdf) 和[尺寸附录](editions/2027/drawings/abu/2027-ABU-Field-and-Objects-V1.1.pdf)调整 L1 护栏、中隔、建造点、共享区、重试区、天空积木间距与朝向，去除旧 L2 台阶，重新摆放大地积木，宝珠改为直径 210 mm。
- **许可记录**　Copyright © 2026 RC_LGrobot contributors。保留[上游 MIT 许可全文及赛事权利说明](licenses/rc2027_field-MIT.txt)，也在 Blender 文本数据中保留副本。上游的仿真验证适用于上游文件，本仓库提供场地展示与编辑模型。

[国内 V4 公告](https://www.robocon.org.cn/sys-nd/142.html) · [印尼组委会规则页](https://aburobocon2027.id/rulebook/) · [本届模型](editions/2027/README.md)

## 2025　飞身上篮

感谢 [ITSRobocon/simulasi-2025](https://github.com/ITSRobocon/simulasi-2025) 提供 Gazebo 球场参考。早期原型参照了[版本 2eb91c5](https://github.com/ITSRobocon/simulasi-2025/tree/2eb91c5a1a1f9c68d6ec5cbd3921740faaa7bcab/models/lapangan)。该版本的包许可字段为 TODO。公开工程直接按[俯视尺寸图](editions/2025/drawings/abu/2025-ABU-Appendix-2.pdf)和[侧视图](editions/2025/drawings/abu/2025-ABU-Appendix-3.pdf)重绘球场、弧线、篮板及篮圈，保留自建篮架、球网、篮球和球架。中场与篮板印刷素材出自赛事附图 2。仓库不含原型使用的 DAE 网格。

## 其他年份与颜色

2002–2024 的模型依据逐届规则、附录、场地图及可辨认的影像资料复建。各届页面分别写明采用的尺寸与推定部分。2002 年的边长取自[中国赛历史专题存档](https://web.archive.org/web/20260907224655/http://www.cnrobocon.net/h-col-146.html)。起点、圆筒、球和白线的规则值与[动画比例推算](editions/2002/README.md#场地复建)分列。

材质参考每届 `model/palette.csv`。规则给出的 RGB 数值按 sRGB 转换。缺少明确数值时保留文字色名、专色编号或图面近似。部分印刷专色色值参考 [Coated](https://gist.github.com/safayetsiddique90/bc137f3f99f8b9ac006817f258cf6355)、[Uncoated](https://gist.github.com/safayetsiddique90/000451694b30e325a2c4611bd9ff6051) 和 [2189 C](https://pmschart.com/pantone/2189-c/)。屏幕近似值仅供显示。

## 文献范围与处理

- **原文**　[SOURCES.csv](SOURCES.csv) 逐件记录 329 份文件，含 97 份规则类文件、196 份场地与道具资料、36 份修订及补充资料。原格式与可阅读的 PDF 作为不同文件登记，不代表存在同样数量的不同规则版本。来源包括赛事网站、[中国赛历史目录](https://web.archive.org/web/20260907224654/http://www.cnrobocon.net/h-col-143.html)、[Internet Archive](https://web.archive.org/)、早期赛事资料包和高校保留的副本。上游链接可能迁移或失效，年份页面使用本仓库内的文件。
- **地域与语言**　按文件实际内容区分国际赛、国内赛和其他赛区。2002、2005 的参考译本由本仓库依英文规则翻译、重排，保留原始条号与页码索引，均已标为非官方译本。年份及国际赛承办地按公布的赛事方案标注，线上版本另列。
- **阅读副本**　旧版 DOC、PPT、XLS 保留原格式，另用 LibreOffice 导出 PDF。部分早期 PDF 重写了索引或补充显示元数据，以修复兼容性警告。变动前后逐页用 Poppler 按长边 1,000 像素渲染比对。2018 年图 1.7 另行删除自动全屏、定时和演示脚本，保留图面。2019 年国际赛规则保留原文件的快速加载索引警告，所有页面可读。2016、2017 年部分原件保留了原有的空白页。
- **复建图**　另有 26 份单页模型投影及一册[矢量图集](atlas/ROBOCON-Field-Atlas.pdf)，不计入上面的 329 份资料。图集采用 A3 横版，每页有比例尺、世界坐标、关键尺寸、局部渲染与建模取舍。请勿由模型反推缺失的官方尺寸。
- **校验**　清单中 `sha256` 是仓库内文件的校验值，`input_sha256` 是本次整理时对应输入文件的校验值。另有 [SHA256SUMS](SHA256SUMS) 覆盖文档、模型和预览图。下载到本地后可在仓库根目录运行 `sha256sum -c SHA256SUMS`。

## 补档与更正

欢迎通过 [Issues](https://github.com/Sonder4/Robocon02-27/issues/new) 提供历年赛事官网、规则原件或更清晰的工程图。请附年份、赛区、版本日期、原图页码和具体差异。版权及署名更正也可在此联系维护者。

## 历届标志

各标志归 ABU、主办方及原权利人所有。图片没有重画，做过裁边、白底和缩放处理；部分早年原图很小，放大后偏软。2023 年未找到清晰的国际赛版本，使用中国赛标志。

| 年份 | 来源 |
|---|---|
| 2002 | [robocon.org.cn 历届页](https://www.robocon.org.cn/h-col-101.html) |
| 2003 | 中国赛官网历届 LOGO `http://www.cnrobocon.net/sys-por/3.html` |
| 2004 | [robocon.org.cn 历届页](https://www.robocon.org.cn/h-col-101.html) |
| 2005 | [robocon.org.cn 历届页](https://www.robocon.org.cn/h-col-101.html) |
| 2006 | 中国赛官网历届赛事 `http://www.cnrobocon.net/h-col-143.html` |
| 2007 | 本仓库该年 ABU 英文规则 |
| 2008 | 中国赛官网历届 LOGO `http://www.cnrobocon.net/sys-por/3.html` |
| 2009 | 中国赛官网历届 LOGO `http://www.cnrobocon.net/sys-por/3.html` |
| 2010 | 本仓库该年 ABU 英文规则 |
| 2011 | 本仓库该年 ABU 英文规则 |
| 2012 | 中国赛官网历届赛事 `http://www.cnrobocon.net/h-col-143.html` |
| 2013 | 中国赛官网历届 LOGO `http://www.cnrobocon.net/sys-por/3.html` |
| 2014 | 本仓库该年 ABU 英文规则 |
| 2015 | 本仓库该年 ABU 英文规则 |
| 2016 | 本仓库该年 ABU 英文规则 |
| 2017 | 本仓库该年 ABU 英文规则 |
| 2018 | 中国赛官网历届 LOGO `http://www.cnrobocon.net/sys-por/3.html` |
| 2019 | 中国赛官网历届 LOGO `http://www.cnrobocon.net/sys-por/3.html` |
| 2020 | 本仓库该年 ABU 英文规则 |
| 2021 | 中国赛官网历届 LOGO `http://www.cnrobocon.net/sys-por/3.html` |
| 2022 | 本仓库该年 ABU 英文规则 |
| 2023 | 本仓库 2023 中国赛规则封面 |
| 2024 | 中国赛官网历届 LOGO `http://www.cnrobocon.net/sys-por/3.html` |
| 2025 | 中国赛官网历届 LOGO `http://www.cnrobocon.net/sys-por/3.html` |
| 2026 | 本仓库该年 ABU 英文规则 |
| 2027 | 本仓库该年 ABU 英文规则 |
