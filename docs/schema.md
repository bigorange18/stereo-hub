# 数据格式

两份 JSON + 一个 HTML 模板，就是全部数据。本页是手写的参考文档，不会被 `scripts/build.py` 覆盖。

- `data/kg.json` —— 语料：论文、文献间引用、外部奠基文献、数据集、方法族。
- `data/milestones.json` —— 里程碑：技术线、时代、节点。
- `index.html` —— 单页应用；其中两段数据块由脚本注入，其余部分手写。

## 文件职责

| 文件 | 谁写 | 谁读 |
| :--- | :--- | :--- |
| `data/kg.json` | 人（或 `scripts/export.py` 从页面回收） | `build.py` 注入页面、生成 `docs/corpus.md` 与 `docs/foundations.md` |
| `data/milestones.json` | 人 | `build.py` 注入页面、生成 `docs/milestones.md` |
| `index.html`（`/*<KG>*/`、`/*<MG>*/` 两段） | `build.py` | 浏览器 |
| `docs/{corpus,foundations,milestones}.md` | `build.py` | 人 |
| `docs/schema.md`、`README.md` | 人 | 人 |

## data/kg.json

顶层对象，六个键，顺序固定：

```json
{
  "papers":   [ ... ],   // 104 篇语料
  "ext":      [ ... ],   // 60 篇外部奠基文献
  "datasets": [ ... ],   // 14 个数据集
  "families": [ ... ],   // 8 个方法族
  "cites":    [ ... ],   // 381 条语料内部引用边
  "grounds":  [ ... ]    // 863 条「语料 → 外部文献」的引用关系
}
```

### papers[]

| 字段 | 类型 | 含义 |
| :--- | :--- | :--- |
| `i` | int | 论文编号，唯一；页面上的 `pX` 即 `p{i}`，所有视图通用 |
| `t` | string | 标题（英文原文） |
| `y` | int | 年份，以正式发表为准 |
| `s` | string | 线索：`event`（事件相机立体）或 `temporal`（时序 / 视频立体） |
| `v` | string | 出处（期刊 / 会议），可能为空 |
| `l` | string | 主方法族 id，见 `families[]`；未标注为 `"untagged"` |
| `c` | int | 语料内被引次数 = `cites[]` 中指向它的边数 |
| `o` | int | 引文数 = 它指向语料内其它论文的边数 |
| `f` | string[] | 全部方法族标签（可多属；`l` 是其中的主族） |
| `d` | string[] | 用到的数据集 id，见 `datasets[]` |
| `ft` | bool | 是否已获得全文 |
| `cb` | int | OpenAlex 口径的总被引（跨语料，不可与 `c` 混用） |

### cites[]

`[from, to]` 二元数组，表示 `p{from}` 引用了 `p{to}`。只记录语料内部互引；不允许自环。

**一致性约束**（`build.py` 会逐条校验）：对每篇论文，`c` 必须等于入度、`o` 必须等于出度；`cites[]` 两端必须是已存在的编号。

### ext[]

| 字段 | 类型 | 含义 |
| :--- | :--- | :--- |
| `id` | string | `e` + 6 位数字（如 `e617923`），必须匹配 `^e\d{6}$` |
| `t` | string | 标题 |
| `y` | int | 年份 |
| `c` | int | 被语料内文献引用的次数 |
| `g` | bool | `true` = 检索缺口：综述窗口内、主题相关，但最初检索式没有覆盖到（页面标红） |

`ext[]` 的顺序就是「外部奠基」视图里的条形顺序，不强制排序。

### grounds[]

`[paper_i, ext_id]` 二元数组，表示 `p{paper_i}` 引用了外部文献 `ext_id`。是「外部奠基」视图里「引用该文献的语料」列表的数据来源，也用于统计 88 / 104 篇语料的覆盖情况。

> 历史遗留：早期导出里这一列的第二项是纯数字（如 `38475`）。`scripts/export.py` 会统一补零成 `"e038475"` 写回，`build.py` 只接受带 `e` 前缀的写法。

### datasets[]

| 字段 | 类型 | 含义 |
| :--- | :--- | :--- |
| `id` | string | 数据集名称，也是 `papers[].d` 里引用的值（如 `KITTI 2015`、`DSEC`） |
| `t` | string | 显示名 |
| `c` | int | 提及篇数（生成时的缓存值，页面以 `papers[].d` 现算为准） |

### families[]

| 字段 | 类型 | 含义 |
| :--- | :--- | :--- |
| `id` | string | 方法族 id（如 `event–frame fusion`、`cost volume / 3D CNN`） |
| `t` | string | 显示名 |
| `c` | int | 属该族的篇数（缓存值，页面以 `papers[].f` 现算为准） |

## data/milestones.json

```json
{
  "schema": 1,
  "updated": "2026-12-06",
  "note": "……",
  "tracks": [ ... ],   // 5 条技术线
  "eras":   [ ... ],   // 6 个连续时代
  "nodes":  [ ... ]    // 37 个里程碑
}
```

### 顶层

| 字段 | 类型 | 含义 |
| :--- | :--- | :--- |
| `schema` | int | 格式版本，当前为 `1` |
| `updated` | string | 最近一次人工编辑日期（`YYYY-MM-DD`），不发版也可以只改它 |
| `note` | string | 给未来的自己看的说明，会随数据注入页面 |

### tracks[]

| 字段 | 类型 | 含义 |
| :--- | :--- | :--- |
| `id` | string | `frame` / `event` / `temporal` / `sensor` / `data` |
| `name` | string | 中文全名，用于图例与详情 |
| `short` | string | 两字简称，用于详情里的「技术线」 |
| `color` | string | `#rrggbb`，页面圆点与图例的颜色 |

### eras[]

| 字段 | 类型 | 含义 |
| :--- | :--- | :--- |
| `id` | string | `e1` … `e6` |
| `from` / `to` | int | 年份区间，闭区间 |
| `name` | string | 时代名（如「奠基：协同优化与评测范式」） |
| `sum` | string | 一段话总结，显示在时代标题下方 |

**约束**：区间必须连续（`next.from == prev.to + 1`），`from <= to`；每个节点的年份必须落在且只落在一个区间内。

### nodes[]

| 字段 | 类型 | 含义 |
| :--- | :--- | :--- |
| `id` | string | 稳定标识，建议 `m{year}-{slug}`，如 `m2018-psmnet`；页面用它在视图间跳转 |
| `year` | int | 年份（正式发表） |
| `track` | string | 技术线 id，见 `tracks[]` |
| `kind` | string | `algorithm` / `sensor` / `dataset` / `benchmark` / `survey` / `system` |
| `title` | string | 英文标题，需与数据源一致（不一致只警告，不失败） |
| `zh` | string | 中文短名，页面卡片上显示的第一个词 |
| `venue` | string | 发表处，可省略 |
| `why` | string | 一句话说明「为什么这一步重要」，12–160 字；页面卡片最多显示两行，超出截断 |
| `ref` | object | 必须且只能有 `{"ext": "e123456"}` 或 `{"paper": 42}` 之一，指向 `kg.json` 里的真实条目 |

`nodes[]` 必须按 `year` 升序排列（同一年内部顺序自由），否则构建失败。

## index.html 的数据块契约

页面里只有两处由脚本维护，形如：

```js
const KG = /*<KG>*/{ ... }/*</KG>*/;
const MG = /*<MG>*/{ ... }/*</MG>*/;
```

- `build.py` 用正则 `/\*<KG>\*/.*?/\*</KG>\*/` 整段替换，两段都必须恰好出现一次；
- 序列化时「顶层对象逐键换行、数组每元素一行、元素内联单行」，所以 `cites` / `grounds` 在文件里是一行一条，git diff 能看出具体改了哪条边；
- 想从页面反推数据（比如只在浏览器里调试过），用 `scripts/export.py` 把 `KG` 回收成 `data/kg.json`，再跑 `build.py` 让两边一致。

## 新增一篇文献的最小步骤

1. 在 `papers[]` 末尾加一条，`i` 取当前最大值 + 1；填 `i/t/y/s/v/l/c/o/f/d/ft/cb` 全部字段。
2. 在 `cites[]` 补上它与已有论文的双向关系，并同步修正相关论文的 `c` / `o`（否则校验失败）。
3. 如有外部文献引用，在 `grounds[]` 加 `[i, "eXXXXXX"]`；外部文献本身不在 `ext[]` 时先补 `ext[]`。
4. `python scripts/build.py` → `python scripts/build.py --check` 应为 0。
5. 如果这篇够得上里程碑，再改 `data/milestones.json`。
