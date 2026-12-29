#!/usr/bin/env python
"""Generate deterministic 30-degree isometric industrial icon geometry (24x24)."""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "inputs", "data", "icons.json")


def num(x):
    v = float(x)
    return int(v) if v.is_integer() else v


def iso(cx, cy, w, h, z, top="p", left="s", right="p"):
    """Isometric box: 30-degree projection with three shaded faces."""
    return [
        ("path", "M%s %s L%s %s L%s %s L%s %s Z" % (num(cx), num(cy - h), num(cx + w), num(cy),
                                                     num(cx), num(cy + h), num(cx - w), num(cy)), top),
        ("path", "M%s %s L%s %s L%s %s L%s %s Z" % (num(cx - w), num(cy), num(cx), num(cy + h),
                                                     num(cx), num(cy + h + z), num(cx - w), num(cy + z)), left),
        ("path", "M%s %s L%s %s L%s %s L%s %s Z" % (num(cx + w), num(cy), num(cx), num(cy + h),
                                                     num(cx), num(cy + h + z), num(cx + w), num(cy + z)), right),
    ]


ICON_ROWS = [
    # ---------------- 动力 Power ----------------
    ("gearbox", "齿轮箱", "动力", iso(12, 8, 6, 3, 6) + [
        ("circle", "12", "8", "1.6", "a"), ("line", "12 11 L12 17", "p")]),
    ("motor", "电动机", "动力", iso(12, 8, 5.5, 2.75, 5.5) + [
        ("path", "M9 10.5 Q12 6 15 10.5", "a"), ("line", "12 14 L12 19", "p")]),
    ("pump", "离心泵", "动力", iso(11, 9, 5, 2.5, 5) + [
        ("circle", "17.5", "8", "2.2", "a"), ("line", "4 9 L6 9", "p")]),
    ("cylinder", "气缸", "动力", iso(12, 8, 4, 2, 7) + [
        ("line", "12 4 L12 6", "a"), ("line", "8 16 L16 16", "a")]),
    ("turbine", "涡轮", "动力", iso(12, 9, 6, 3, 5) + [
        ("path", "M8.5 9 L15.5 9 M12 5.5 L12 12.5", "a")]),
    ("crankshaft", "曲轴", "动力", iso(10, 9, 4, 2, 5) + [
        ("path", "M14 12 L17 10 L19 11", "a"), ("circle", "19", "11", "1.2", "a")]),

    # ---------------- 流体 Fluid ----------------
    ("valve", "阀门", "流体", iso(12, 9, 5, 2.5, 5) + [
        ("path", "M12 4 L12 7 M9 4 L15 4", "a"), ("circle", "12", "4", "1.2", "a")]),
    ("elbow", "管道弯头", "流体", iso(9.5, 10, 3.5, 1.75, 5) + [
        ("path", "M9.5 10 L16 6.5 L16 13", "a"), ("line", "6 10 L9.5 10", "p")]),
    ("tank", "储罐", "流体", iso(12, 8, 5, 2.5, 7) + [
        ("path", "M7 13 Q12 15.5 17 13", "a"), ("line", "12 3.5 L12 5.5", "p")]),
    ("flowmeter", "流量计", "流体", iso(12, 9, 5, 2.5, 5) + [
        ("circle", "12", "9", "1.8", "a"), ("line", "12 9 L13.5 7.5", "p")]),
    ("nozzle", "喷嘴", "流体", iso(11, 9, 4, 2, 5) + [
        ("path", "M15 9 L19 7 M15 9 L19 11", "a"), ("circle", "19.5", "9", "0.9", "a")]),
    ("cooling", "冷却塔", "流体", iso(12, 9, 5, 2.5, 6) + [
        ("path", "M9 6.5 Q12 3 15 6.5", "s"), ("line", "12 3 L12 1.5", "a")]),

    # ---------------- 控制 Control ----------------
    ("gauge", "仪表盘", "控制", iso(12, 9, 5, 2.5, 5) + [
        ("circle", "12", "8.5", "2", "a"), ("line", "12 8.5 L13.5 7", "p")]),
    ("breaker", "断路器", "控制", iso(12, 8, 5.5, 2.75, 6) + [
        ("path", "M9.5 8 L14.5 10.5", "a"), ("circle", "9.5", "8", "1", "a")]),
    ("sensor", "传感器", "控制", iso(11, 9, 4, 2, 5) + [
        ("path", "M16 6.5 Q18.5 9 16 11.5", "a"), ("circle", "11", "9", "1.2", "a")]),
    ("relay", "继电器", "控制", iso(12, 9, 4.5, 2.25, 5) + [
        ("path", "M8.5 14 L6 14 M15.5 11 L18 11", "a"), ("circle", "12", "9", "1.2", "a")]),
    ("switch", "拨动开关", "控制", iso(12, 9, 5, 2.5, 5) + [
        ("line", "10 8 L14 5.5", "a"), ("circle", "14", "5.5", "1.2", "a")]),
    ("beacon", "信号灯", "控制", iso(12, 10, 4, 2, 4) + [
        ("line", "12 5 L12 8", "p"), ("circle", "12", "4", "2", "a")]),

    # ---------------- 结构 Structure ----------------
    ("bracket", "支架", "结构", iso(12, 8, 5, 2.5, 6) + [
        ("path", "M6 16 L6 20 L10 20", "a")]),
    ("bolt", "六角螺栓", "结构", iso(12, 8, 4, 2, 6) + [
        ("path", "M9.5 6.5 L12 5 L14.5 6.5", "a"), ("line", "12 5 L12 2.5", "p")]),
    ("beam", "梁柱", "结构", iso(12, 7, 4, 2, 9) + [
        ("line", "8 13 L16 13", "a")]),
    ("conveyor", "传送带", "结构", iso(11, 9, 5, 2.5, 4) + [
        ("path", "M16 9.5 L20 7.5 M16 12 L20 10", "a"), ("circle", "5", "15", "1", "a")]),
    ("arm", "机械臂", "结构", iso(9, 10, 4, 2, 5) + [
        ("path", "M12 8 L17 4 L20 6", "a"), ("circle", "17", "4", "1.1", "a")]),
    ("plinth", "底座", "结构", iso(12, 9, 7, 3.5, 5) + [
        ("path", "M5 16 L19 16", "a")]),
]

GROUPS = ["动力", "流体", "控制", "结构"]
PALETTE = {
    "dark": {"bg": "#0d1117", "panel": "#161c24", "primary": "#dfe7ef", "secondary": "#7d90a6", "accent": "#ff9f43", "grid": "#2b3948"},
    "light": {"bg": "#f1f4f8", "panel": "#ffffff", "primary": "#233447", "secondary": "#71849a", "accent": "#c96a10", "grid": "#d5dfea"},
}


def prim_to_obj(p):
    k = p[0]
    if k == "line":
        if any(ch.isalpha() for ch in p[1]):
            return {"t": "path", "d": "M" + p[1], "r": p[2]}
        vals = p[1].split()
        return {"t": "line", "x1": num(vals[0]), "y1": num(vals[1]), "x2": num(vals[2]), "y2": num(vals[3]), "r": p[2]}
    if k == "circle":
        return {"t": "circle", "cx": num(p[1]), "cy": num(p[2]), "rad": num(p[3]), "r": p[4]}
    if k == "ellipse":
        return {"t": "ellipse", "cx": num(p[1]), "cy": num(p[2]), "rx": num(p[3]), "ry": num(p[4]), "r": p[5]}
    if k == "rect":
        return {"t": "rect", "x": num(p[1]), "y": num(p[2]), "w": num(p[3]), "h": num(p[4]), "rx": num(p[5]), "r": p[6]}
    if k == "path":
        return {"t": "path", "d": p[1], "r": p[2]}
    raise ValueError("unknown primitive " + k)


def main():
    icons = [{"id": cid, "name": name, "group": group, "prims": [prim_to_obj(p) for p in prims]}
             for cid, name, group, prims in ICON_ROWS]
    data = {"system": "industrial-iso-icons", "version": "1.0.0", "grid": 24, "stroke": 1.5,
            "linecap": "round", "linejoin": "round", "padding": 1.5, "groups": GROUPS,
            "palette": PALETTE, "icons": icons}
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("generated %d icons -> %s" % (len(icons), OUT))


if __name__ == "__main__":
    main()
