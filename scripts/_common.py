"""stereo-hub 公共工具：路径、读写、JSON 格式化。

仅使用标准库，兼容 Python 3.7+。所有文本统一 UTF-8（无 BOM）、LF 换行。
"""
import io
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

INDEX = "index.html"
KG_JSON = "data/kg.json"
MG_JSON = "data/milestones.json"


def path(rel):
    return os.path.join(ROOT, rel)


def read_text(rel):
    with io.open(path(rel), encoding="utf-8", newline="") as f:
        return f.read()


def write_text(rel, text):
    full = path(rel)
    parent = os.path.dirname(full)
    if parent and not os.path.isdir(parent):
        os.makedirs(parent)
    with io.open(full, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def load_json(rel):
    return json.loads(read_text(rel))


def inline_json(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(", ", ": "))


def _flat(value):
    """标量，或元素全为标量的列表。"""
    if isinstance(value, list):
        return all(not isinstance(x, (dict, list)) for x in value)
    return not isinstance(value, (dict, list))


def _inline_dict(obj):
    """所有值都是标量 / 标量列表，或再嵌套一层这样的字典 -> 允许单行。"""
    for value in obj.values():
        if isinstance(value, dict):
            if not _inline_dict(value):
                return False
        elif isinstance(value, list):
            if not _flat(value):
                return False
        elif isinstance(value, (dict, list)):
            return False
    return True


def js_dump(obj, level=0):
    """顶层对象逐键换行；数组每个元素一行、元素内部保持单行，便于 git diff。

    cites / grounds 这类标量对数组会渲染成 ``[45, 210],`` 一行一条。
    """
    pad = "  " * level
    if isinstance(obj, dict):
        if not obj:
            return "{}"
        if _inline_dict(obj):
            return inline_json(obj)
        parts = [
            "  " * (level + 1) + json.dumps(k, ensure_ascii=False) + ": " + js_dump(v, level + 1)
            for k, v in obj.items()
        ]
        return "{\n" + ",\n".join(parts) + "\n" + pad + "}"
    if isinstance(obj, list):
        if not obj:
            return "[]"
        if _flat(obj):
            return inline_json(obj)
        parts = ["  " * (level + 1) + js_dump(x, level + 1) for x in obj]
        return "[\n" + ",\n".join(parts) + "\n" + pad + "]"
    return json.dumps(obj, ensure_ascii=False)


def cell(text, limit=None):
    """Markdown 表格单元格：转义竖线、折叠换行、可选截断。"""
    s = str(text if text is not None else "").replace("\r", " ").replace("\n", " ").replace("|", "\\|").strip()
    if limit and len(s) > limit:
        s = s[: limit - 1] + "…"
    return s or "—"


def table(headers, rows):
    out = ["| " + " | ".join(headers) + " |",
           "|" + "|".join([":---"] + ["---:"] * (len(headers) - 1)) + "|"]
    for row in rows:
        out.append("| " + " | ".join(str(c) for c in row) + " |")
    return "\n".join(out)
