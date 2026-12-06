# stereo-hub

双目 / 事件相机立体视觉的**文献知识图谱**与**里程碑时间线**。

一个离线打开就能用的单页应用：把 104 篇语料、381 条文献间引用、60 篇外部奠基文献和 37 个人工编排的里程碑，画成一张可点击、可筛选、可跳转的图。

English: [README.en.md](README.en.md)

- 在线版：<https://bigorange18.github.io/stereo-hub/> — 由 `.github/workflows/pages.yml` 在每次 push 到 `main` 后自动发布（仓库 **Settings → Pages → Source** 已设为 `GitHub Actions`）
- 本地版：直接用浏览器打开 `index.html`，无需服务器、无需联网、无第三方依赖。

## 五个视图

| 视图 | 回答的问题 | 主要数据 |
| :--- | :--- | :--- |
| **引用时序图** | 谁引了谁、这个领域是怎么长出来的 | `papers[]` + `cites[]` |
| **方法族演化** | 每个方法族（事件–帧融合、代价体、自监督……）每年有多少篇 | `papers[].f` / `l` |
| **数据集采用** | 哪些数据集被反复使用、哪些只是昙花一现 | `papers[].d` + `datasets[]` |
| **外部奠基** | 语料共同继承了哪些「圈外」工作；检索又漏了谁 | `ext[]` + `grounds[]` |
| **里程碑** | 每条技术线上，哪几步真正改变了此后大家做事的方式 | `milestones.json` |

交互约定：

- 点任意节点 / 条形 / 里程碑 → 右侧出现详情；再点一次空白处取消选中。
- 选中后一跳邻居高亮，其余淡出；详情里的编号（`pX`、`eXXXXXX`、`mXXXX-…`）在所有视图间通用。
- URL 带 hash 可直接分享某个视图：`index.html#cite`、`#family`、`#dataset`、`#ext`、`#mile`。

## 仓库结构

```
.
├── index.html                 # 单页应用（GitHub Pages 入口），KG / MG 两段数据由脚本注入
├── data/
│   ├── kg.json                # 语料：论文、引用边、外部文献、数据集、方法族
│   └── milestones.json        # 里程碑：技术线、时代、节点
├── docs/
│   ├── schema.md              # 数据格式说明（手写）
│   ├── corpus.md              # 语料总览与全量清单（生成）
│   ├── foundations.md         # 外部奠基文献与检索缺口（生成）
│   └── milestones.md          # 里程碑时间线（生成）
├── scripts/
│   ├── build.py               # 校验 + 把 data/ 注入 index.html + 生成 docs/
│   ├── export.py              # 反向：index.html → data/kg.json
│   └── _common.py             # 读写与 JS 序列化工具（仅标准库）
└── .github/workflows/
    ├── check.yml              # CI：校验 data/ 与页面、文档是否同步
    └── pages.yml              # 部署：push 到 main 后把仓库根目录发布到 GitHub Pages
```

## 数据从哪来

- **语料（104 篇）**：2016–2026 年间与双目立体、事件相机立体、时序 / 视频立体相关的研究，经检索 + 人工筛选后保留。元数据（标题、出处、年份、OpenAlex 总被引）来自 [OpenAlex](https://openalex.org/)（CC0），主题线索、方法族标签、数据集标注为人工整理。
- **引用边（381 条）**：只记录语料内部互引，保证每篇的 `c`（被引）/ `o`（引文）与边集自洽，`build.py` 会校验。
- **外部奠基（60 篇）**：被语料共同引用、本身却不在语料内的工作（Marr–Poggio、SGM、DVS、KITTI……），代表这个领域默认继承的方法与基准。其中 6 篇标为 `g: true`——综述窗口内、主题相关、但最初的检索式没覆盖到，页面里标红，是补语料时的优先项。
- **里程碑（37 个）**：人工编排的判断，不是检索结果。详见下文。

一眼看数（随数据变化，以 `docs/corpus.md` 为准）：

| 项目 | 数值 |
| :--- | ---: |
| 纳入文献 | 104 篇（事件相机立体 67 · 时序 / 视频立体 37） |
| 文献间引用边 | 381 条 |
| 外部奠基文献 | 60 篇（其中 6 篇检索缺口） |
| 数据集 / 方法族 | 14 / 8 |
| 有全文 | 46 篇 |
| 未标注主族 | 26 篇 |
| 里程碑节点 | 37 个（6 个时代 · 5 条技术线） |

## 里程碑的收录标准

一个节点能进时间线，至少满足一条：

1. 提出了一种此后被反复沿用的范式（如 SGM 的半全局聚合、PSMNet 的代价体 + 3D CNN）；
2. 提供了长期使用的基线或基准（KITTI、DSEC、SceneFlow）；
3. 开启了一个新的子方向（事件相机立体、时序立体、零样本泛化）；
4. 让某类数据第一次变得可用（DVS / DAVIS 传感器）。

同一工作不重复收录；年份以正式发表为准（与 OpenAlex 元数据可能差 1 年）。节点分成 6 个连续时代（1976–2003 / 2004–2014 / 2015–2017 / 2018–2020 / 2021–2023 / 2024–2026）与 5 条技术线：通用双目、事件相机立体、时序 / 视频立体、传感器 / 硬件、数据集 / 基准。

## 改数据、重建

数据以 `data/` 为唯一事实来源，`index.html` 与 `docs/*.md` 是它的渲染结果。

```bash
python scripts/build.py           # 校验数据 → 注入数据块 → 生成 docs/
python scripts/build.py --check   # 只校验页面 / 文档是否与 data/ 同步（CI 用，不同步退出码 1）
python scripts/export.py          # 反向：从 index.html 回收 data/kg.json（--dry-run 只统计）
```

三条约定：

1. `index.html` 里被 `/*<KG>*/ … /*</KG>*/` 与 `/*<MG>*/ … /*</MG>*/` 包住的两段数据由 `build.py` 生成，手改会被下一次构建覆盖；改数据请改 `data/*.json`。
2. `docs/corpus.md`、`docs/foundations.md`、`docs/milestones.md` 同样是生成物；`docs/schema.md` 与 `README.md` 是手写的，不会被覆盖。
3. 所有文本 UTF-8（无 BOM）、LF 换行；脚本只用标准库，兼容 Python 3.7+。

## 校验

`build.py` 在写文件前会做一轮数据体检，任何一条不通过都不会落盘：

- 论文编号唯一、字段齐全、`s` 只能是 `event` / `temporal`；
- `cites[]` 的起点终点都存在且无自环，每篇的 `c` / `o` 与实际入度 / 出度一致；
- `grounds[]` 里的论文与外部文献都存在，`ext[].id` 形如 `e123456`；
- 里程碑：`ref` 必须且只能指向一个论文或外部文献，年份升序且落在唯一的时代区间内，时代区间连续；
- 页面里 `/*<KG>*/`、`/*<MG>*/` 各恰好一处，且不再引用已删除的 `viewer_zs.html`。

CI（`.github/workflows/check.yml`）在每次 push / PR 时跑 `python scripts/build.py --check`：谁改了 `data/` 却忘了重建页面，会直接失败。`pages.yml` 在同一分支上 push 时把仓库根目录（`index.html` + `data/` + `docs/`）发布到 GitHub Pages。

## 已知边界

- 语料不完备：6 篇该进未进的文献已标红，2020 年只有 1 篇，事件相机之外的传感器覆盖偏薄。
- 26 篇没有主族标签（页面与 `corpus.md` 里显示为「未标注」）；`p1` 的出处只有 `AI` 两个字符，属脏数据。
- 引用边只统计语料内部，跨语料的真实影响力请参考每篇的 `cb`（OpenAlex 总被引）。
- 页面是手写的原生 JS + SVG，没有构建工具；大改交互前先跑一遍 `python scripts/build.py --check` 确认数据没被动过。

## 数据格式

`data/kg.json` 与 `data/milestones.json` 的字段说明见 [docs/schema.md](docs/schema.md)。

## 许可

- 代码与页面（`index.html`、`scripts/`）：[Apache License 2.0](LICENSE)。
- 文献元数据（标题、出处、年份、OpenAlex 总被引）来自 [OpenAlex](https://openalex.org/)（CC0），标题与摘要版权归原作者。
- 本仓库整理的引用边、方法族标签与里程碑编排随仓库以同一许可提供；转载或引用请注明 stereo-hub。
