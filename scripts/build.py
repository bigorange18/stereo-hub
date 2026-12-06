#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""stereo-hub 构建脚本。

把 data/kg.json 与 data/milestones.json 注入 index.html 的
``/*<KG>*/.../*</KG>*/``、``/*<MG>*/.../*</MG>*/`` 两段，并生成 docs/ 下的
统计文档。

用法::

    python scripts/build.py            # 写入 index.html 与 docs/
    python scripts/build.py --check    # 只校验数据与文件是否同步（CI 用）

数据校验失败时以非零码退出，不会写入任何文件。
"""
import argparse
import collections
import difflib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from _common import (  # noqa: E402
    INDEX, KG_JSON, MG_JSON, cell, js_dump, load_json, read_text, table, write_text,
)

KG_RE = re.compile(r"/\*<KG>\*/.*?/\*</KG>\*/", re.S)
MG_RE = re.compile(r"/\*<MG>\*/.*?/\*</MG>\*/", re.S)

KINDS = ("algorithm", "sensor", "dataset", "benchmark", "survey", "system")
KIND_ZH = {
    "algorithm": "算法",
    "sensor": "传感器",
    "dataset": "数据集",
    "benchmark": "基准/评测",
    "survey": "综述",
    "system": "系统",
}
SECTORS = (("event", "事件相机立体"), ("temporal", "时序 / 视频立体"))
YEARS = (2016, 2026)


class DataError(Exception):
    pass


# ---------------------------------------------------------------- 校验 ----

def check(kg, mg, html):
    warn = []
    errs = []

    def need(cond, msg):
        if not cond:
            errs.append(msg)

    # --- 页面标记 ---
    need(len(KG_RE.findall(html)) == 1, "index.html 中 /*<KG>*/.../*</KG>*/ 标记必须恰好出现 1 次")
    need(len(MG_RE.findall(html)) == 1, "index.html 中 /*<MG>*/.../*</MG>*/ 标记必须恰好出现 1 次")
    need("viewer_zs.html" not in html, "index.html 仍引用不存在的 viewer_zs.html")

    # --- 语料 ---
    papers = kg.get("papers") or []
    need(len(papers) > 0, "data/kg.json 缺少 papers")
    by_i = {}
    for p in papers:
        for key in ("i", "t", "y", "s", "l", "c", "o", "f", "d", "ft", "cb"):
            need(key in p, "papers[%s] 缺少字段 %s" % (p.get("i"), key))
        i = p.get("i")
        need(isinstance(i, int), "papers[].i 必须是整数: %r" % (i,))
        need(i not in by_i, "论文编号重复: p%s" % i)
        by_i[i] = p
        need(p.get("s") in ("event", "temporal"), "p%s 的线索 s 非法: %r" % (i, p.get("s")))
        need(isinstance(p.get("y"), int) and 1900 <= p["y"] <= 2100, "p%s 年份非法: %r" % (i, p.get("y")))
        need(isinstance(p.get("ft"), bool), "p%s 的 ft 必须是布尔值" % i)
        need(isinstance(p.get("f"), list) and isinstance(p.get("d"), list), "p%s 的 f/d 必须是数组" % i)

    fam_ids = {f["id"] for f in kg.get("families") or []}
    ds_ids = {d["id"] for d in kg.get("datasets") or []}
    for p in papers:
        if p.get("l") != "untagged" and p["l"] not in fam_ids:
            warn.append("p%s 的主族 %r 不在 families 中" % (p["i"], p["l"]))
        for d in p.get("d") or []:
            if d not in ds_ids:
                warn.append("p%s 引用了未登记的数据集 %r" % (p["i"], d))

    cites = kg.get("cites") or []
    indeg, outdeg = collections.Counter(), collections.Counter()
    for edge in cites:
        need(isinstance(edge, list) and len(edge) == 2, "cites 中存在非法边: %r" % (edge,))
        s, t = edge
        need(s in by_i, "cites 中的起点 p%s 不存在" % s)
        need(t in by_i, "cites 中的终点 p%s 不存在" % t)
        need(s != t, "cites 出现自环 p%s" % s)
        outdeg[s] += 1
        indeg[t] += 1
    for p in papers:
        if p["c"] != indeg[p["i"]]:
            errs.append("p%s 的 c=%s 与引用入度 %s 不一致" % (p["i"], p["c"], indeg[p["i"]]))
        if p["o"] != outdeg[p["i"]]:
            errs.append("p%s 的 o=%s 与引用出度 %s 不一致" % (p["i"], p["o"], outdeg[p["i"]]))

    # --- 外部文献与 grounds ---
    ext = kg.get("ext") or []
    ext_by_id = {}
    for e in ext:
        need(re.match(r"^e\d{6}$", str(e.get("id"))), "ext[].id 必须是 e+6 位数字: %r" % (e.get("id"),))
        need(e["id"] not in ext_by_id, "ext id 重复: %s" % e["id"])
        ext_by_id[e["id"]] = e
        need(isinstance(e.get("y"), int), "ext %s 缺少年份" % e["id"])
        need(isinstance(e.get("c"), int), "ext %s 缺少被引次数" % e["id"])
        need(isinstance(e.get("g"), bool), "ext %s 的 g 必须是布尔值" % e["id"])
    covered = set()
    for g in kg.get("grounds") or []:
        need(isinstance(g, list) and len(g) == 2, "grounds 中存在非法链接: %r" % (g,))
        pi, eid = g
        need(pi in by_i, "grounds 中的论文 p%s 不存在" % pi)
        need(eid in ext_by_id, "grounds 中的外部文献 %r 不存在" % (eid,))
        covered.add(pi)

    # --- 里程碑 ---
    tracks = mg.get("tracks") or []
    track_by_id = {}
    for t in tracks:
        need(re.match(r"^#[0-9a-fA-F]{6}$", str(t.get("color"))), "track %r 的颜色非法" % (t.get("id"),))
        track_by_id[t["id"]] = t
    eras = mg.get("eras") or []
    need(bool(eras), "milestones.json 缺少 eras")
    nodes = mg.get("nodes") or []
    need(len(nodes) > 0, "milestones.json 缺少 nodes")
    for a, b in zip(eras, eras[1:]):
        need(a["from"] <= a["to"], "时代 %s 的年份区间非法" % a["id"])
        need(b["from"] == a["to"] + 1, "时代 %s 与 %s 的年份不连续" % (a["id"], b["id"]))
    ids = set()
    last_year = None
    for m in nodes:
        need(m.get("id") and m["id"] not in ids, "里程碑 id 重复或缺失: %r" % (m.get("id"),))
        ids.add(m.get("id"))
        need(m.get("track") in track_by_id, "里程碑 %s 的技术线非法: %r" % (m.get("id"), m.get("track")))
        need(m.get("kind") in KINDS, "里程碑 %s 的类型非法: %r" % (m.get("id"), m.get("kind")))
        need(isinstance(m.get("year"), int), "里程碑 %s 缺少年份" % m.get("id"))
        if last_year is not None:
            need(m["year"] >= last_year, "里程碑未按年份排序：%s 出现在 %s 之后" % (m["id"], last_year))
        last_year = m["year"]
        hits = [e["id"] for e in eras if e["from"] <= m["year"] <= e["to"]]
        need(len(hits) == 1, "里程碑 %s 的年份 %s 未落入唯一时代" % (m["id"], m["year"]))
        for key in ("zh", "title", "why"):
            need(bool(m.get(key)), "里程碑 %s 缺少字段 %s" % (m.get("id"), key))
        ref = m.get("ref") or {}
        need(("ext" in ref) != ("paper" in ref), "里程碑 %s 必须且只能有 ext 或 paper 之一" % m.get("id"))
        src = None
        if "ext" in ref:
            need(ref["ext"] in ext_by_id, "里程碑 %s 指向不存在的 ext %r" % (m.get("id"), ref["ext"]))
            src = ext_by_id.get(ref["ext"], {}).get("t")
        else:
            need(ref["paper"] in by_i, "里程碑 %s 指向不存在的 paper p%r" % (m.get("id"), ref["paper"]))
            src = by_i.get(ref["paper"], {}).get("t")
        if src and _norm(src) != _norm(m.get("title", "")):
            warn.append("里程碑 %s 的标题与数据源不完全一致：%r" % (m.get("id"), src))
        if not 12 <= len(m.get("why", "")) <= 160:
            warn.append("里程碑 %s 的 why 长度异常（%d 字）" % (m.get("id"), len(m.get("why", ""))))

    if errs:
        raise DataError("\n".join("  - " + e for e in errs))
    return warn


def _norm(s):
    return re.sub(r"[^0-9a-z]+", "", str(s).lower())


# ---------------------------------------------------------------- 页面 ----

def render_html(kg, mg):
    html = read_text(INDEX)
    html = KG_RE.sub(lambda m: "/*<KG>*/" + js_dump(kg) + "/*</KG>*/", html, count=1)
    html = MG_RE.sub(lambda m: "/*<MG>*/" + js_dump(mg) + "/*</MG>*/", html, count=1)
    return html


# ---------------------------------------------------------------- 文档 ----

def render_corpus(kg):
    papers = kg["papers"]
    by_i = {p["i"]: p for p in papers}
    n = len(papers)
    ev = [p for p in papers if p["s"] == "event"]
    tp = [p for p in papers if p["s"] == "temporal"]
    ft = [p for p in papers if p["ft"]]
    untagged = [p for p in papers if p.get("l") == "untagged"]
    no_venue = [p for p in papers if not (p.get("v") or "").strip()]
    fam_count = collections.Counter(p.get("l") or "untagged" for p in papers)
    ds_count = collections.Counter()
    for p in papers:
        for d in p.get("d") or []:
            ds_count[d] += 1
    years = collections.Counter(p["y"] for p in papers)
    cs = sorted((p["c"] for p in papers))
    avg = sum(cs) / float(n)
    median = (cs[n // 2] if n % 2 else (cs[n // 2 - 1] + cs[n // 2]) / 2.0)

    lines = [
        "# 语料总览",
        "",
        "> 本页由 `scripts/build.py` 从 `data/kg.json` 自动生成，请勿手工编辑。",
        "",
        "**%d 篇**纳入文献：事件相机立体 %d 篇、时序 / 视频立体 %d 篇，覆盖 %d–%d 年；"
        "%d 条文献间引用；%d 篇有全文。"
        % (n, len(ev), len(tp), years and min(years), max(years), len(kg["cites"]), len(ft)),
        "",
        "## 一眼看数",
        "",
        table(["项目", "数值"], [
            ["纳入文献", n],
            ["　事件相机立体", len(ev)],
            ["　时序 / 视频立体", len(tp)],
            ["文献间引用边", len(kg["cites"])],
            ["外部奠基文献", "%d（缺口 %d）" % (len(kg["ext"]), sum(1 for e in kg["ext"] if e["g"]))],
            ["数据集 / 方法族", "%d / %d" % (len(kg["datasets"]), len(kg["families"]))],
            ["有全文", len(ft)],
            ["未标注主族", len(untagged)],
            ["缺出处", len(no_venue)],
            ["语料内被引", "平均 %.1f · 中位 %.1f · 最高 %d" % (avg, median, cs[-1])],
            ["年份分布", "%d 篇集中在 %s" % (max(years.values()), "、".join(
                str(y) for y, c in sorted(years.items()) if c == max(years.values())))],
        ]),
        "",
        "## 年份 × 线索",
        "",
    ]
    rows = []
    for y in range(YEARS[0], YEARS[1] + 1):
        e = sum(1 for p in ev if p["y"] == y)
        t = sum(1 for p in tp if p["y"] == y)
        rows.append([y, e or "—", t or "—", e + t])
    rows.append(["**合计**", len(ev), len(tp), n])
    lines += [table(["年份", "事件", "时序", "合计"], rows), ""]

    lines += ["## 方法族分布（按主族）", "",
              table(["方法族", "中文", "篇数", "占比"], [
                  [cell(f["id"]), cell(FAMILY_ZH.get(f["id"], "")), fam_count.get(f["id"], 0),
                   "%.0f%%" % (100.0 * fam_count.get(f["id"], 0) / n)]
                  for f in kg["families"]
              ] + [["**未标注**", "—", len(untagged), "%.0f%%" % (100.0 * len(untagged) / n)]]),
              ""]

    lines += ["## 数据集提及", "",
              table(["数据集", "提及篇数"], [[cell(d), ds_count.get(d["id"], 0)]
                                          for d in sorted(kg["datasets"], key=lambda x: -ds_count.get(x["id"], 0))]),
              "",
              "> 仅统计摘要 / 标签中明确出现的数据集，多数论文未点名，因此这是下界。",
              ""]

    top = sorted(papers, key=lambda p: (-p["c"], p["i"]))[:20]
    lines += ["## 高被引 Top 20（按语料内被引）", "",
              table(["#", "编号", "年份", "标题", "出处", "被引", "引文"], [
                  [i + 1, "p%d" % p["i"], p["y"], cell(p["t"]), cell(p.get("v") or "—", 64), p["c"], p["o"]]
                  for i, p in enumerate(top)
              ]), ""]

    lines += ["## 全量清单", "",
              table(["编号", "年份", "线索", "标题", "出处", "主族", "被引", "引文", "全文"], [
                  ["p%d" % p["i"], p["y"], "事件" if p["s"] == "event" else "时序",
                   cell(p["t"]), cell(p.get("v") or "—", 56), cell(p.get("l") or "untagged"),
                   p["c"], p["o"], "✓" if p["ft"] else ""]
                  for p in sorted(papers, key=lambda p: p["i"])
              ]), ""]

    lines += ["## 待补", ""]
    if untagged:
        lines.append("- 未标注主族（%d 篇）：%s" % (len(untagged), "、".join("p%d" % p["i"] for p in untagged)))
    if no_venue:
        lines.append("- 缺出处（%d 篇）：%s" % (len(no_venue), "、".join("p%d" % p["i"] for p in no_venue)))
    weird = [p for p in papers if p.get("v") and len(p["v"]) <= 6]
    if weird:
        lines.append("- 出处过短、疑似脏数据：%s" % "、".join("p%d（%r）" % (p["i"], p["v"]) for p in weird))
    lines.append("- 方法族为单标签主族；一篇文献可属于多个族，完整标签见 `data/kg.json` 的 `papers[].f`。")
    lines.append("")
    return "\n".join(lines)


FAMILY_ZH = {
    "spiking/neuromorphic hardware": "脉冲 / 神经形态",
    "event–frame fusion": "事件–帧融合",
    "self/semi-supervised": "自 / 半监督",
    "zero-shot / generalization": "零样本 / 泛化",
    "cost volume / 3D CNN": "代价体 / 3D CNN",
    "recurrent/temporal fusion": "时序 / 循环融合",
    "real-time / efficient": "实时 / 高效",
    "event-only": "事件专用",
    "untagged": "未标注",
}


def render_foundations(kg):
    ext = kg["ext"]
    papers = kg["papers"]
    by_i = {p["i"]: p for p in papers}
    gaps = sorted([e for e in ext if e["g"]], key=lambda e: -e["c"])
    rest = sorted([e for e in ext if not e["g"]], key=lambda e: (-e["c"], e["y"]))
    covered = collections.Counter()
    for pi, eid in kg["grounds"]:
        covered[pi] += 1
    miss = sorted(set(p["i"] for p in papers) - set(covered))
    top = rest[:1] + gaps[:1]

    lines = [
        "# 外部奠基文献",
        "",
        "> 本页由 `scripts/build.py` 从 `data/kg.json` 的 `ext[]` 与 `grounds[]` 自动生成，请勿手工编辑。",
        "",
        "`ext[]` 是 104 篇语料共同引用、但本身不在语料内的文献，代表这个领域默认继承的方法、传感器与基准。"
        "`c` 为被语料内文献引用的次数；`g=true`（页面中标红）表示「综述窗口内、主题相关，但检索式未覆盖」的缺口。",
        "",
        "## 总览",
        "",
        table(["项目", "数值"], [
            ["外部文献", len(ext)],
            ["检索缺口", len(gaps)],
            ["grounds 链接", len(kg["grounds"])],
            ["被覆盖的语料", "%d / %d 篇" % (len(covered), len(papers))],
            ["被引最高", "；".join("%s（%d 次）" % (e["t"][:40], e["c"]) for e in top)],
        ]),
        "",
        "## 全量清单（按语料内被引降序）",
        "",
    ]
    rows = []
    for i, e in enumerate(gaps + rest):
        rows.append([i + 1, e["id"], e["y"], cell(e["t"]), e["c"], "红色" if e["g"] else ""])
    lines += [table(["#", "id", "年份", "标题", "被引", "缺口"], rows), ""]

    lines += ["## 检索缺口（g = true）", "",
              "这 6 篇在综述窗口内、与主题相关，但最初的检索式没有覆盖到；页面里以红色标出，"
              "说明语料并不完备。补全语料时优先处理。", ""]
    lines += [table(["id", "年份", "标题", "被语料内引用"], [
        [e["id"], e["y"], cell(e["t"]), e["c"]] for e in gaps
    ]), ""]

    if miss:
        lines += ["## 未被 grounds 覆盖的语料", "",
                  "%d 篇语料没有关联到任何外部文献（可能是新工作，或 OpenAlex 参考文献缺失）：%s。"
                  % (len(miss), "、".join("p%d" % i for i in miss)), ""]
    return "\n".join(lines)


def render_milestones(mg):
    tracks = mg["tracks"]
    track_by_id = {t["id"]: t for t in tracks}
    eras = mg["eras"]
    nodes = sorted(mg["nodes"], key=lambda m: m["year"])
    kind_count = collections.Counter(m["kind"] for m in nodes)
    track_count = collections.Counter(m["track"] for m in nodes)
    paper_refs = sum(1 for m in nodes if "paper" in (m.get("ref") or {}))

    lines = [
        "# 里程碑时间线",
        "",
        "> 本页由 `scripts/build.py` 从 `data/milestones.json` 自动生成，请勿手工编辑。",
        "",
        "里程碑是**人工编排的判断**，不是检索结果：它回答「这条线索上，哪几步改变了此后大家做事的方式」。"
        "收录标准：提出新范式、提供长期基线、或开启一个新子方向；同一工作不重复收录。"
        "年份以正式发表为准，与 OpenAlex 元数据可能相差 1 年。",
        "",
        "## 总览",
        "",
        table(["项目", "数值"], [
            ["节点", len(nodes)],
            ["时代", "%d 个（%d–%d）" % (len(eras), eras[0]["from"], eras[-1]["to"])],
            ["技术线", "；".join("%s %d" % (t["name"], track_count.get(t["id"], 0)) for t in tracks)],
            ["类型", "；".join("%s %d" % (KIND_ZH[k], c) for k, c in kind_count.most_common())],
            ["关联语料内文献", "%d / %d 个节点" % (paper_refs, len(nodes))],
        ]),
        "",
        "技术线配色：" + "；".join("`%s` %s" % (t["color"], t["name"]) for t in tracks) + "。",
        "",
    ]
    for era in eras:
        group = [m for m in nodes if era["from"] <= m["year"] <= era["to"]]
        lines += ["## %d–%d · %s" % (era["from"], era["to"], era["name"]), "",
                  era.get("sum", ""), ""]
        rows = []
        for m in group:
            t = track_by_id[m["track"]]
            ref = m.get("ref") or {}
            link = "p%d" % ref["paper"] if "paper" in ref else ref.get("ext", "—")
            rows.append([m["year"], "**%s**<br>%s" % (cell(m["zh"]), cell(m["title"], 90)),
                         cell(t["name"]), KIND_ZH.get(m["kind"], m["kind"]),
                         cell(m["why"]), "`%s`" % link])
        lines += [table(["年份", "里程碑", "技术线", "类型", "为什么重要", "关联"], rows), ""]

    lines += [
        "## 维护",
        "",
        "- 新增 / 调整节点：编辑 `data/milestones.json`，然后运行 `python scripts/build.py`；"
        "CI 会用 `--check` 校验页面与数据是否同步。",
        "- 每个节点必须且只能引用一个 `ref`：`{\"ext\": \"e123456\"}` 指向 `data/kg.json` 的 `ext[]`，"
        "`{\"paper\": 42}` 指向 `papers[].i`。引用不存在的编号会让构建失败。",
        "- 节点按年份升序排列，年份必须落在某个时代区间内；时代区间必须连续。",
        "- 新增技术线时同步更新 `data/milestones.json` 的 `tracks`；页面图例会跟随数据变化。",
        "",
    ]
    return "\n".join(lines)


def render_all(kg, mg, html):
    return {
        INDEX: render_html(kg, mg),
        "docs/corpus.md": render_corpus(kg),
        "docs/foundations.md": render_foundations(kg),
        "docs/milestones.md": render_milestones(mg),
    }


# ---------------------------------------------------------------- 入口 ----

def main(argv=None):
    ap = argparse.ArgumentParser(description="生成 index.html 数据块与 docs/ 统计文档")
    ap.add_argument("--check", action="store_true", help="只校验，不写文件；文件不同步时返回 1")
    args = ap.parse_args(argv)

    try:
        kg = load_json(KG_JSON)
        mg = load_json(MG_JSON)
        html = read_text(INDEX)
        warn = check(kg, mg, html)
    except DataError as exc:
        print("数据校验失败：")
        print(exc)
        return 2

    for w in warn:
        print("警告: " + w)

    outputs = render_all(kg, mg, html)

    if args.check:
        stale = []
        for rel, text in outputs.items():
            try:
                old = read_text(rel)
            except IOError:
                stale.append((rel, "缺失"))
                continue
            if old != text:
                diff = list(difflib.unified_diff(old.splitlines(), text.splitlines(), lineterm="", n=0))
                stale.append((rel, "%d 行差异" % max(len(diff) - 2, 1)))
        if stale:
            print("以下文件与 data/ 不同步：")
            for rel, why in stale:
                print("  - %s（%s）" % (rel, why))
            print("运行 `python scripts/build.py` 重新生成。")
            return 1
        print("校验通过：页面与文档均与 data/ 同步。")
        return 0

    for rel, text in outputs.items():
        write_text(rel, text)
    print("已生成：")
    for rel, text in outputs.items():
        print("  - %s（%d 行）" % (rel, text.count("\n") + 1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
