#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""从 index.html 回收页面内嵌的 KG 数据，写入 data/kg.json。

页面是给人改的，`data/` 才是数据的唯一来源；这个脚本只用于两种情况：

1. 直接在页面里修了数据，想同步回 `data/`；
2. 初次导入旧版 viewer.html 时做一次性迁移。

它会做一件规范化：`grounds` 里的外部文献编号原本是纯数字（如 38475），
统一补成 `e038475`，与 `ext[].id` 对齐。

用法::

    python scripts/export.py            # 写入 data/kg.json
    python scripts/export.py --dry-run  # 只打印统计
"""
import argparse
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from _common import INDEX, KG_JSON, js_dump, read_text, write_text  # noqa: E402

KG_RE = re.compile(r"/\*<KG>\*/(.*?)/\*</KG>\*/", re.S)


def main(argv=None):
    ap = argparse.ArgumentParser(description="把 index.html 内嵌的 KG 回收为 data/kg.json")
    ap.add_argument("--dry-run", action="store_true", help="只检查与统计，不写文件")
    args = ap.parse_args(argv)

    html = read_text(INDEX)
    found = KG_RE.findall(html)
    if len(found) != 1:
        print("index.html 中 /*<KG>*/.../*</KG>*/ 标记数量异常：%d" % len(found))
        return 1
    try:
        kg = json.loads(found[0])
    except ValueError as exc:
        print("KG 段不是合法 JSON：%s" % exc)
        return 1

    ext_ids = {e.get("id") for e in kg.get("ext") or []}
    fixed, unresolved = 0, []
    for pair in kg.get("grounds") or []:
        eid = pair[1]
        if isinstance(eid, int) or (isinstance(eid, str) and eid.isdigit()):
            eid = "e%06d" % int(eid)
            pair[1] = eid
            fixed += 1
        if eid not in ext_ids:
            unresolved.append(pair)

    papers = kg.get("papers") or []
    covered = {p[0] for p in kg.get("grounds") or [] if p[1] in ext_ids}
    print("papers=%d cites=%d ext=%d datasets=%d families=%d grounds=%d（归一化 %d）"
          % (len(papers), len(kg.get("cites") or []), len(ext_ids),
             len(kg.get("datasets") or []), len(kg.get("families") or []),
             len(kg.get("grounds") or []), fixed))
    print("grounds 覆盖 %d/%d 篇语料" % (len(covered), len(papers)))
    if unresolved:
        print("无法解析的 grounds 链接 %d 条（示例：%r）" % (len(unresolved), unresolved[:5]))
        return 1

    if args.dry_run:
        return 0

    text = js_dump(kg) + "\n"
    write_text(KG_JSON, text)
    print("已写入 %s（%d 行）" % (KG_JSON, text.count("\n")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
