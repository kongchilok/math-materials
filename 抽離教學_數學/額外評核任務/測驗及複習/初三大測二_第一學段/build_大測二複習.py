# -*- coding: utf-8 -*-
r"""
build_大測二複習.py — 初三數學 第一學段 大測二（2026-12-07，甲乙丙）調適方向＋複習練習

來源（同資料夾，外來原稿，未入庫）：
  26-27_初三甲乙丙_第一學段_數學科_大測二_原卷.docx（29 題，A 部 95＋B 部 25＝120 分，80 分鐘）
  26-27_初三_第一學段_數學科_大測二_複習紙.docx（大班複習紙，題型與題序幾乎等同原卷）
使用者 2026-12-01：「睇完之後出一份調適方向和複習練習題」。

產出（三份，docx 由本腳本出；PDF 用 office-pdf-convert）：
  調適方向_初三數學大測二            ── 給教師：逐題難點＋「基本調適／加強調適」兩級建議＋待確認事項
  複習練習_初三數學大測二_學生版      ── 照原卷題序 1–29 逐題仿題（只改數字／圖），
                                        特別卷建議加提示的位置印同一款提示（「（提示：…）」、步驟框）
  複習練習_初三數學大測二_教師答案版  ── 答案＋評分＋「本練習↔大測題號↔調適處理↔複習紙同類題」對照
我定的（未問使用者，見調適方向 §4）：
  - 第 29 題只出 (1)①（②、(2) 建議特別卷不設）；複習全卷 A 部 95＋B 部 18＝113 分。
  - 選擇題正確選項位置與原卷全部錯開（14 題無一相同）。
  - 教學設計：主 D7 提示卡＋輔 D2 步驟格（沿用大測一特別卷的「（提示：…）」與填充框架）。
版面層：import ..\..\..\初三數學\融合班講義練習\08_圓的有關性質\新修訂\circle_common.py（跨資料夾依賴）。
`python build_大測二複習.py --verify`：用作圖座標重算全部角度與長度。
逐題驗算見《驗算_初三數學大測二.md》。
"""
import io
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(
    HERE, '..', '..', '..', '初三數學', '融合班講義練習', '08_圓的有關性質', '新修訂')))
from circle_common import *  # noqa: E402,F401,F403
from omml_docx import MediaRegistry, _tbl, expand_image, image_para  # noqa: E402,F401
import circle_common as cc  # noqa: E402

if hasattr(sys.stdout, 'buffer'):
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

FIG = os.path.join(HERE, '_tmp_fig')
cc.FIG = FIG
UNIT = '大測二複習（旋轉、圓的有關性質）'
BASE = '複習練習_初三數學大測二'
FOOT = '初三數學．大測二複習練習'
PAREN = '（　　　）'
SHORT = '＿＿＿＿'


# ================================ SVG 小工具 ================================
def svg(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<rect width="{w}" height="{h}" fill="#fff"/>{body}</svg>')


def T(x, y, s, fs=17, it=True, anchor='middle'):
    st = ' font-style="italic"' if it else ''
    fam = 'Times New Roman' if it else 'Calibri, Microsoft JhengHei'
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{fs}"{st} text-anchor="{anchor}" '
            f'dominant-baseline="middle" font-family="{fam}">{s}</text>')


def L(p, q, w=1.8, dash=False):
    d = ' stroke-dasharray="6 4"' if dash else ''
    return (f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" '
            f'stroke="#000" stroke-width="{w}"{d}/>')


def PG(pts, fill='none', w=1.8):
    s = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    return f'<polygon points="{s}" fill="{fill}" stroke="#000" stroke-width="{w}"/>'


def DOT(p, r=2.8):
    return f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="#000"/>'


def ARROW_AXES(ox, oy, x0, x1, y0, y1, fs=15, lab=True):
    """x 軸由 x0 到 x1、y 軸由 y1(上) 到 y0(下)（像素座標），附箭頭與 x、y、O。"""
    out = [L((x0, oy), (x1, oy), 1.4), L((ox, y0), (ox, y1), 1.4),
           PG([(x1, oy), (x1 - 8, oy - 4), (x1 - 8, oy + 4)], fill='#000', w=1),
           PG([(ox, y1), (ox - 4, y1 + 8), (ox + 4, y1 + 8)], fill='#000', w=1)]
    if lab:
        out += [T(x1 - 2, oy + 13, 'x', fs), T(ox + 11, y1 + 4, 'y', fs), T(ox - 9, oy + 12, 'O', fs)]
    return ''.join(out)


def rot(p, c, deg):
    t = math.radians(deg)
    x, y = p[0] - c[0], p[1] - c[1]
    return (c[0] + x * math.cos(t) - y * math.sin(t), c[1] + x * math.sin(t) + y * math.cos(t))


def pol(deg, r=1.0):
    a = math.radians(deg)
    return (r * math.cos(a), r * math.sin(a))


def to_px(p, o, s):
    """數學座標（y 向上）→ 像素。o＝原點像素位置，s＝每單位像素。"""
    return (o[0] + p[0] * s, o[1] - p[1] * s)


# ================================ 幾何資料（圖與 --verify 共用） ================================
# 第 3 題：△ABC 繞 A 逆時針 40° 得 △ADE；∠ACB＝70°
G3_A = (0.0, 0.0)
G3_C = (3.3, 1.0)
_u = ((G3_A[0] - G3_C[0]), (G3_A[1] - G3_C[1]))
_n = math.hypot(*_u)
_u = rot((_u[0] / _n, _u[1] / _n), (0, 0), 70)       # 由 CA 方向轉 70°（逆時針）＝CB 方向
G3_B = (G3_C[0] + 1.25 * _u[0], G3_C[1] + 1.25 * _u[1])
G3_D, G3_E = rot(G3_B, G3_A, 40), rot(G3_C, G3_A, 40)

# 第 16 題：△ABC 繞 A 順時針 60° 得 △ADE；AC＝5
G16_A = (0.0, 0.0)
G16_B = (-1.9, 2.9)
G16_C = (-0.3, 2.45)
G16_D, G16_E = rot(G16_B, G16_A, -60), rot(G16_C, G16_A, -60)

# 第 24 題：△OAB 繞 O 逆時針 80° 得 △OCD
G24_O = (0.0, 0.0)
G24_A = (1.7, 1.0)
G24_B = (2.5, 2.1)
G24_C, G24_D = rot(G24_A, G24_O, 80), rot(G24_B, G24_O, 80)

# 第 27 題：r＝4，AB 直徑（A 在左），E 在 OB 上 OE＝2；∠AED＝45°
_t27, _s27 = 1 + math.sqrt(7), -1 + math.sqrt(7)
G27 = {'A': (-4.0, 0.0), 'B': (4.0, 0.0), 'E': (2.0, 0.0),
       'D': (2 - _t27, _t27), 'C': (2 + _s27, -_s27)}

# 第 28 題：繞 A 逆時針 40°；∠B＝70°、∠BAC＝80°、∠C＝30°（AB＝1）
G28_B = (0.0, 0.0)
G28_A = pol(70)
G28_C = (2 * math.sin(math.radians(80)), 0.0)
G28_D, G28_E = rot(G28_B, G28_A, 40), rot(G28_C, G28_A, 40)

# 第 29 題：∠DOC＝140°、CD＝CA（點的極角）
G29 = {'D': 200, 'C': 340, 'A': 120}


# ================================ 圖 ================================
def f_flag(kind):
    """第 2 題：旗形。kind＝'orig'／'r90'（逆時針 90°）／'r180'／'r270'／'mirror'。"""
    base = [(0, -1.6), (0, 1.6), (1.5, 1.0), (0, 0.4)]       # 旗桿＋三角旗（數學座標）
    pole = [(0, -1.6), (0, 1.6)]
    deg = {'orig': 0, 'r90': 90, 'r180': 180, 'r270': 270}.get(kind, 0)

    def tf(p):
        if kind == 'mirror':
            p = (-p[0], p[1])
        return rot(p, (0, 0), deg)
    o, s = (60, 60), 26
    flag = [to_px(tf(p), o, s) for p in base[1:]]
    pl = [to_px(tf(p), o, s) for p in pole]
    body = (f'<rect x="4" y="4" width="112" height="112" fill="none" stroke="#000" stroke-width="1" '
            f'stroke-dasharray="4 3"/>' + L(pl[0], pl[1], 3) + PG(flag, fill='#bbb', w=1.6))
    return svg(120, 120, body)


def f_grid(xmin, xmax, ymin, ymax, s=26, ticks=False, extra=None):
    """方格座標紙；extra(px)＝回傳額外 SVG 的函式，參數為數學座標→像素的轉換。"""
    pad = 22
    W_, H_ = (xmax - xmin) * s + 2 * pad, (ymax - ymin) * s + 2 * pad
    o = (pad - xmin * s, pad + ymax * s)
    px = lambda p: to_px(p, o, s)  # noqa: E731
    out = []
    for i in range(xmin, xmax + 1):
        out.append(L(px((i, ymin)), px((i, ymax)), 0.7, dash=True))
    for j in range(ymin, ymax + 1):
        out.append(L(px((xmin, j)), px((xmax, j)), 0.7, dash=True))
    out.append(ARROW_AXES(o[0], o[1], pad - 8, W_ - 4, H_ - 6, 4))
    if ticks:
        for i in range(xmin, xmax + 1):
            if i:
                out.append(T(px((i, 0))[0], o[1] + 12, str(i), 12, it=False))
        for j in range(ymin, ymax + 1):
            if j:
                out.append(T(o[0] - 10, px((0, j))[1], str(j), 12, it=False))
    if extra:
        out.append(extra(px))
    return svg(int(W_), int(H_), ''.join(out))


def f5():
    return f_grid(-3, 3, -3, 3, s=24, extra=lambda px: DOT(px((-2, -3)), 3.2) + T(px((-2, -3))[0] - 12,
                                                                                    px((-2, -3))[1] - 4, 'A', 15))


def f6_orig():
    tri = [(2, 3), (3, 0), (2, 0)]

    def ex(px):
        p = [px(q) for q in tri]
        return (PG(p, w=1.8) + T(p[0][0] + 10, p[0][1] - 4, 'A', 15) + T(p[1][0] + 4, p[1][1] + 12, 'B', 15)
                + T(p[2][0] - 2, p[2][1] + 12, 'C', 15))
    return f_sketch(tri, ex_override=ex, size=(150, 120), lab=True)


def f_sketch(tri, ex_override=None, size=(120, 110), lab=True):
    """第 6 題選項：無刻度小坐標系＋三角形。"""
    w, h = size
    o, s = (w / 2, h / 2 + 4), 13
    body = ARROW_AXES(o[0], o[1], 8, w - 4, h - 4, 6, fs=13, lab=lab)
    if ex_override:
        body += ex_override(lambda p: to_px(p, o, s))
    else:
        body += PG([to_px(p, o, s) for p in tri], w=1.8)
    return svg(w, h, body)


def f_cang(vertex, ends, center=True, lab1=True):
    """第 11、12 題選項：單位圓上畫一個角（vertex、ends 為數學座標），角內標「1」。"""
    o, s = (60, 58), 46
    px = lambda p: to_px(p, o, s)  # noqa: E731
    out = [f'<circle cx="{o[0]}" cy="{o[1]}" r="{s}" fill="none" stroke="#000" stroke-width="1.8"/>']
    if center:
        out.append(DOT(o, 2.6) + T(o[0] + 9, o[1] + 11, 'O', 14))
    v = px(vertex)
    for e in ends:
        out.append(L(v, px(e), 1.6))
    if lab1:
        a1 = math.atan2(ends[0][1] - vertex[1], ends[0][0] - vertex[0])
        a2 = math.atan2(ends[1][1] - vertex[1], ends[1][0] - vertex[0])
        am = (a1 + a2) / 2
        if abs(a1 - a2) > math.pi:
            am += math.pi
        out.append(T(v[0] + 17 * math.cos(am), v[1] - 17 * math.sin(am), '1', 13, it=False))
    return svg(120, 116, ''.join(out))


def f15():
    """第 15 題：網格；△① 繞點 C 順時針 90° 得 △②；A、B、C 三點備選。"""
    s, pad = 30, 10
    cols_, rows_ = 7, 6
    px = lambda p: (pad + p[0] * s, pad + (rows_ - p[1]) * s)  # noqa: E731
    out = []
    for i in range(cols_ + 1):
        out.append(L(px((i, 0)), px((i, rows_)), 0.8, dash=True))
    for j in range(rows_ + 1):
        out.append(L(px((0, j)), px((cols_, j)), 0.8, dash=True))
    t1 = [(3, 3), (3, 5), (4, 3)]
    t2 = [(4, 2), (6, 2), (4, 1)]
    out.append(PG([px(p) for p in t1], fill='#ccc'))
    out.append(PG([px(p) for p in t2], fill='#ccc'))
    out.append(T(*px((3.32, 3.6)), '①', 14, it=False))
    out.append(T(*px((4.6, 1.68)), '②', 14, it=False))
    for k, p, off in (('A', (2, 3), (-10, -9)), ('B', (5, 4), (10, -9)), ('C', (3, 2), (-10, 10))):
        q = px(p)
        out.append(DOT(q, 3.2) + T(q[0] + off[0], q[1] + off[1], k, 16))
    return svg(cols_ * s + 2 * pad, rows_ * s + 2 * pad, ''.join(out))


def f_tri_rot(P, names, s=34, size=(240, 190), dash=None, offs=None):
    """一般平面圖（旋轉題）：P＝{名: 數學座標}，names＝要連的多邊形 list。"""
    xs = [p[0] for p in P.values()]
    ys = [p[1] for p in P.values()]
    w, h = size
    o = (w / 2 - (max(xs) + min(xs)) / 2 * s, h / 2 + (max(ys) + min(ys)) / 2 * s)
    px = lambda p: to_px(p, o, s)  # noqa: E731
    out = []
    for poly in names:
        out.append(PG([px(P[k]) for k in poly]))
    for a, b in (dash or []):
        out.append(L(px(P[a]), px(P[b]), 1.5, dash=True))
    offs = offs or {}
    for k, p in P.items():
        q = px(p)
        dx, dy = offs.get(k, (0, -13))
        out.append(T(q[0] + dx, q[1] + dy, k, 17))
    return svg(w, h, ''.join(out))


def f19():
    """第 19 題：半圓 MN（圓心 O），P、Q 在半圓上。"""
    o, r = (150, 130), 105
    px = lambda d: (o[0] + r * math.cos(math.radians(d)), o[1] - r * math.sin(math.radians(d)))  # noqa: E731
    pts = {'M': 180, 'P': 125, 'Q': 50, 'N': 0}
    out = [f'<path d="M {o[0] - r} {o[1]} A {r} {r} 0 0 1 {o[0] + r} {o[1]}" fill="none" stroke="#000" '
           f'stroke-width="1.8"/>', L((o[0] - r, o[1]), (o[0] + r, o[1]))]
    out += [L(o, px(125)), L(o, px(50)), L(px(180), px(50), 1.5), L(px(125), px(0), 1.5)]
    out.append(DOT(o, 2.8) + T(o[0], o[1] + 15, 'O', 17))
    for k, d in pts.items():
        q = px(d)
        lx, ly = o[0] + (r + 15) * math.cos(math.radians(d)), o[1] - (r + 15) * math.sin(math.radians(d))
        if d in (0, 180):
            ly += 2
        out.append(T(lx, ly, k, 17))
    return svg(300, 160, ''.join(out))


def f28():
    P = {'A': G28_A, 'B': G28_B, 'C': G28_C, 'D': G28_D, 'E': G28_E}
    return f_tri_rot(P, [('A', 'B', 'C'), ('A', 'D', 'E')], s=118, size=(300, 170),
                     dash=[('C', 'E')], offs={'B': (-6, 12), 'C': (6, 12), 'D': (0, 14), 'E': (12, -4),
                                             'A': (0, -13)})


def f29():
    pts = {k: (v, 1.1) for k, v in G29.items()}
    D, A = pol(G29['D']), pol(G29['A'])
    B = (D[0] + 0.75 * (D[0] - A[0]), D[1] + 0.75 * (D[1] - A[1]))
    pts['B'] = ('xy', B[0], B[1], (-12, 6))
    return circ(pts, segs=[('A', 'B'), ('B', 'C'), ('C', 'A'), ('O', 'C'), ('O', 'D'), ('D', 'C')],
                r=80, size=(300, 230), olab=(4, -10))


FIGS = {
    'q2': lambda: f_flag('orig'),
    'q2A': lambda: f_flag('mirror'), 'q2B': lambda: f_flag('r180'),
    'q2C': lambda: f_flag('r90'), 'q2D': lambda: f_flag('r270'),
    'q3': lambda: f_tri_rot({'A': G3_A, 'B': G3_B, 'C': G3_C, 'D': G3_D, 'E': G3_E},
                            [('A', 'B', 'C'), ('A', 'D', 'E')], s=44, size=(240, 200),
                            offs={'A': (-12, 4), 'B': (12, 4), 'C': (0, -14), 'D': (12, -4), 'E': (-10, -10)}),
    'q5': f5,
    'q6': f6_orig,
    'q6A': lambda: f_sketch([(-2, 3), (-3, 0), (-2, 0)]),
    'q6B': lambda: f_sketch([(-2, -3), (-3, 0), (-2, 0)]),
    'q6C': lambda: f_sketch([(2, -3), (3, 0), (2, 0)]),
    'q6D': lambda: f_sketch([(-3, -2), (0, -3), (0, -2)]),
    'q10': lambda: circ({'A': (180, 1.1), 'B': (0, 1.1), 'C': (40, 1.1), 'D': (80, 1.1), 'E': (120, 1.1)},
                        segs=[('A', 'B'), ('O', 'C'), ('O', 'D'), ('O', 'E')], olab=(-4, 18)),
    # 第 11 題：A 頂點在圓上、B 頂點在圓內（非圓心）、C 頂點在圓心（正確）、D 頂點在圓外
    'q11A': lambda: f_cang(pol(240), [pol(60), pol(10)]),
    'q11B': lambda: f_cang((-0.35, 0.3), [pol(250), pol(330)]),
    'q11C': lambda: f_cang((0, 0), [pol(220), pol(320)]),
    'q11D': lambda: f_cang((0.0, -1.25), [pol(120), pol(60)]),
    # 第 12 題：A 頂點在圓心、B 一邊不和圓再相交、C 頂點在圓內、D 圓周角（正確）
    'q12A': lambda: f_cang((0, 0), [pol(200), pol(300)], lab1=False),
    'q12B': lambda: f_cang(pol(270), [pol(130), (1.25, -1.15)], lab1=False),
    'q12C': lambda: f_cang((0.25, -0.35), [pol(150), pol(30)], lab1=False),
    'q12D': lambda: f_cang(pol(100), [pol(220), pol(320)], lab1=False),
    'q13': lambda: circ({'A': (210, 1.1), 'B': (310, 1.1), 'C': (90, 1.1)},
                        segs=[('O', 'A'), ('O', 'B'), ('C', 'A'), ('C', 'B')], olab=(-4, -12)),
    'q14': lambda: circ({'A': (165, 1.1), 'B': (90, 1.1), 'C': (15, 1.1), 'D': (270, 1.1)},
                        segs=[('A', 'B'), ('B', 'C'), ('C', 'D'), ('D', 'A')], olab=(8, 6)),
    'q15': f15,
    'q16': lambda: f_tri_rot({'A': G16_A, 'B': G16_B, 'C': G16_C, 'D': G16_D, 'E': G16_E},
                             [('A', 'B', 'C'), ('A', 'D', 'E')], s=36, size=(260, 160), dash=[('C', 'E')],
                             offs={'A': (0, 14), 'B': (-10, -8), 'C': (-4, -14), 'D': (12, -6), 'E': (10, 8)}),
    'q18': lambda: circ({'C': (180, 1.1), 'D': (0, 1.1), 'E': (300, 1.1)},
                        segs=[('C', 'D'), ('C', 'E'), ('D', 'E')], olab=(-4, -12)),
    'q19': f19,
    'q20': lambda: circ({'A': (10, 1.1), 'B': (55, 1.1), 'C': (120, 1.1), 'D': (165, 1.1)},
                        segs=[('O', 'A'), ('O', 'B'), ('O', 'C'), ('O', 'D')],
                        angles=[('O', 'A', 'B', '1', 22), ('O', 'C', 'D', '2', 22)], olab=(-4, 18)),
    'q21': lambda: circ({'A': (215, 1.1), 'B': (325, 1.1), 'C': (100, 1.1)},
                        segs=[('O', 'A'), ('O', 'B'), ('C', 'A'), ('C', 'B')], olab=(-4, -12)),
    'q22': lambda: circ({'A': (270, 1.15), 'B': (90, 1.1), 'C': (205, 1.1)},
                        segs=[('A', 'B'), ('A', 'C'), ('B', 'C')], olab=(10, 4)),
    'q23': lambda: f_grid(-5, 5, -5, 5, s=22, ticks=True, extra=lambda px: (
        PG([px((-4, 1)), px((-2, 4)), px((-1, 1))]) + T(px((-4, 1))[0] - 10, px((-4, 1))[1] + 4, 'A', 15)
        + T(px((-2, 4))[0], px((-2, 4))[1] - 11, 'B', 15) + T(px((-1, 1))[0] + 9, px((-1, 1))[1] + 9, 'C', 15))),
    'q24': lambda: f_tri_rot({'O': G24_O, 'A': G24_A, 'B': G24_B, 'C': G24_C, 'D': G24_D},
                             [('O', 'A', 'B'), ('O', 'C', 'D')], s=40, size=(260, 160),
                             offs={'O': (0, 14), 'A': (12, 4), 'B': (12, -6), 'C': (-12, 4), 'D': (-10, -10)}),
    'q25': lambda: circ({'A': (90, 1.1), 'B': (220, 1.1), 'C': (320, 1.1)},
                        segs=[('A', 'B'), ('A', 'C'), ('B', 'C')], olab=(8, 4)),
    'q26': lambda: circ({'A': (90, 1.1), 'B': (270, 1.1), 'C': (math.degrees(math.asin(0.8)), 1.1),
                         'D': (180 - math.degrees(math.asin(0.8)), 1.1), 'E': ('xy', 0, 0.8, (10, 12))},
                        segs=[('A', 'B'), ('C', 'D')], olab=(10, 4)),
    'q27': lambda: circ({k: ('xy', p[0] / 4, p[1] / 4, off) for (k, p), off in zip(
        G27.items(), [(-12, 0), (12, 0), (4, 14), (-6, -12), (8, 10)])},
        segs=[('A', 'B'), ('C', 'D')], olab=(-4, 16)),
    'q28': f28,
    'q29': f29,
}


def F(media, key, w=4.0):
    return expand_image(cc.fig(FIGS[key](), 'f_' + key, w), media)


def cut_tail(xml):
    i = xml.rfind('</w:tbl>')
    return xml[:i + len('</w:tbl>')]


# ================================ 版面元件 ================================
def P_(s, sz=None, bold=False, keep=True):
    kw = {'sz': sz} if sz else {}
    return tight(para(nm(s), bold=bold, keep_next=keep, **kw), line=290, after=30)


def hint(s):
    return tight(para(nm('（提示：' + s + '）'), sz=21, keep_next=True), line=290, after=30)


def opts_line(items, per=4):
    """選項排成段落（放在左右兩欄的左欄內用）。"""
    out = []
    for i in range(0, len(items), per):
        seg = '　　'.join(f'{"ABCD"[i + j]}．{items[i + j]}' for j in range(per) if i + j < len(items))
        out.append(tight(para(nm(seg), ind=280, keep_next=True), line=290, after=30))
    return out


def opts_tbl(items, per=4):
    w = W_IN // per
    rows = []
    for i in range(0, len(items), per):
        rows.append([[tight(para(nm(f'{"ABCD"[i + j]}．{items[i + j]}')), line=290, after=20)]
                     for j in range(per)])
    return _tbl(rows, [w] * (per - 1) + [W_IN - w * (per - 1)], border='none', trailing_blank=False)


def img_opts(media, keys, w=2.6):
    cells = [[tight(para(f'{"ABCD"[i]}．'), line=260, after=0), F(media, k, w)] for i, k in enumerate(keys)]
    n = len(keys)
    cw = W_IN // n
    return _tbl([cells], [cw] * (n - 1) + [W_IN - cw * (n - 1)], border='none', trailing_blank=False)


def side_box(media, main, key, w=4.0, pct=0.66):
    return cut_tail(aside_layout(main, [F(media, key, w)], main_pct=pct, media=media, boxed=True)) + GAP


def MC(media, n, stem, items, per=4, key=None, w=3.6, hint_=None, pct=0.66):
    main = [P_(f'{n}．{stem}{PAREN}')]
    if hint_:
        main.append(hint(hint_))
    if key:
        return side_box(media, main + opts_line(items, per if per <= 2 else 2), key, w, pct)
    return pbox(main + [opts_tbl(items, per)])


def FILL(media, n, lines_, key=None, w=3.6, hint_=None, pct=0.66):
    main = [P_(f'{n}．{lines_[0]}')] + [P_(x) for x in lines_[1:]]
    if hint_:
        main.append(hint(hint_))
    if key:
        return side_box(media, main, key, w, pct)
    return pbox(main)


def frame(rows):
    """步驟框：左欄「做什麼」灰底、右欄填寫（含＿＿）。"""
    w1 = int(W_IN * 0.36)
    out = []
    for a, b in rows:
        out.append([{'p': [tight(para(nm(a), sz=21), line=280, after=10)], 'shd': GREY_FILL},
                    {'p': [tight(para(nm(b), sz=22), line=300, after=10)]}])
    return keep_together(_tbl(out, [w1, W_IN - w1], trailing_blank=False))


# ================================ 學生版 ================================
def student():
    M = MediaRegistry()
    P = [masthead('初三數學', UNIT, '複習練習'), student_info_row()]
    P.append(para('全卷 113 分（A 部 95 分＋B 部 18 分）　建議 70 分鐘　不可使用計算機　得分：＿＿＿＿／113', bold=True))
    P.append(para('選擇題把字母寫在括號內；填空題寫在橫線上；解答題要寫出詳細過程，答案化到最簡。'
                  '看到「提示」或步驟框，先照著做。', sz=22))

    P.append(heading('A 部（共 95 分）'))
    P.append(heading('一、選擇題（共 28 分，每題 2 分）'))
    P.append(MC(M, 1, '下列現象中，屬於旋轉的是',
                ['拉開抽屜', '汽車在筆直的公路上行駛', '小朋友從滑梯滑下', '摩天輪的轉動'], per=2))
    P.append(pbox([P_(f'2．下列選項中，不能由右下圖（旗子）旋轉得到的是{PAREN}'),
                   cut_tail(aside_layout([hint('旋轉只會「轉」，不會「翻轉」。')],
                                         [F(M, 'q2', 2.3)], main_pct=0.75, media=M)),
                   img_opts(M, ['q2A', 'q2B', 'q2C', 'q2D'], 2.3)]))
    P.append(MC(M, 3, '如圖，將 △ABC 繞點 A 按逆時針方向旋轉得到 △ADE。若 {∠ACB=70°}，則 {∠AED} 的度數是',
                ['{40°}', '{50°}', '{70°}', '{110°}'], key='q3', w=3.8, hint_='旋轉前後，對應角相等。'))
    P.append(MC(M, 4, '若點 {A(m,-5)} 與點 {B(2,n)} 關於原點對稱，則點 {P(m,n)} 的座標為',
                ['{(-2,5)}', '{(2,-5)}', '{(-2,-5)}', '{(2,5)}'],
                hint_='關於原點對稱：{(x,y)} 變成 {(-x,-y)}。先求 {m=}＿＿，{n=}＿＿。'))
    P.append(MC(M, 5, '如圖，點 {A(-2,-3)} 關於原點的對稱點座標是',
                ['{(-2,3)}', '{(2,-3)}', '{(-3,-2)}', '{(2,3)}'], key='q5', w=3.4,
                hint_='橫座標、縱座標都變號。'))
    P.append(pbox([cut_tail(aside_layout(
        [P_('6．△ABC 在平面直角坐標系中的位置如右圖所示。把 △ABC 各點的座標 {A(2,3)}、{B(3,0)}、{C(2,0)} '
            f'都乘以 {{-1}}，依次連接這些點，所得到的圖形是{PAREN}'),
         hint('先寫新座標：{A\'}(＿,＿)，{B\'}(＿,＿)，{C\'}(＿,＿)，再選圖。')],
        [F(M, 'q6', 3.0)], main_pct=0.70, media=M)),
        img_opts(M, ['q6A', 'q6B', 'q6C', 'q6D'], 2.6)]))
    P.append(MC(M, 7, '下列說法中錯誤的是',
                ['半圓是弧', '直徑是圓中最長的弦', '等弧的長度相等', '長度相等的兩條弧是等弧'], per=2))
    P.append(MC(M, 8, '已知 {⊙O} 中最長的弦長是 12，則 {⊙O} 的半徑是', ['3', '6', '12', '24'],
                hint_='圓中最長的弦是直徑。'))
    P.append(MC(M, 9, '如圖，AB 是 {⊙O} 的直徑，{AB⊥CD} 於 E，{CD=10}，則 CE 為',
                ['4', '5', '6', '10'], key='q26', w=3.2, hint_='垂直於弦的直徑平分這條弦。'))
    P.append(MC(M, 10, '如圖，AB 是 {⊙O} 的直徑，{arc(BC)=arc(CD)=arc(DE)}，若 {∠COD=40°}，則 {∠AOE} 的度數是',
                ['{80°}', '{40°}', '{60°}', '{120°}'], key='q10', w=3.6,
                hint_='相等的弧所對的圓心角相等；{∠AOB=180°}。'))
    P.append(pbox([P_(f'11．下列各選項中，{{∠1}} 是圓心角的是{PAREN}'), hint('圓心角：頂點在圓心。'),
                   img_opts(M, ['q11A', 'q11B', 'q11C', 'q11D'], 2.5)]))
    P.append(pbox([P_(f'12．下列各選項中，圖中的角是圓周角的是{PAREN}'),
                   hint('圓周角：頂點在圓上，兩邊都和圓再相交。'),
                   img_opts(M, ['q12A', 'q12B', 'q12C', 'q12D'], 2.5)]))
    P.append(MC(M, 13, '如圖，點 A、B、C 在 {⊙O} 上，若 {∠AOB=100°}，則 {∠ACB} 為',
                ['{100°}', '{80°}', '{50°}', '{40°}'], key='q13', w=3.4,
                hint_='同一條弧所對的圓周角等於圓心角的一半。'))
    P.append(MC(M, 14, '如圖，四邊形 ABCD 內接於 {⊙O}，{∠ABC=105°}，則 {∠ADC} 的度數是',
                ['{105°}', '{75°}', '{85°}', '{95°}'], key='q14', w=3.4,
                hint_='圓內接四邊形的對角互補（相加等於 {180°}）。'))

    P.append(heading('二、填空題（共 26 分，每格 2 分）'))
    P.append(FILL(M, 15, ['如圖，在小正方形組成的網格中，圖②是由圖①經過旋轉變換得到的，'
                          '其旋轉中心是點＿＿＿＿（填「A」「B」或「C」）。'], key='q15', w=4.2, pct=0.58))
    P.append(FILL(M, 16, ['如圖，將 △ABC 繞點 A 按順時針方向旋轉 {60°} 得到 △ADE，連接 CE。'
                          f'若 {{AC=5}}，則 {{CE=}}{SHORT}。'], key='q16', w=4.2,
                  hint_='{AC=AE}，{∠CAE=60°}，△ACE 是什麼三角形？'))
    P.append(FILL(M, 17, ['經過同一條直線上的三個點，＿＿＿＿＿（填「能」或「不能」）作一個圓。']))
    P.append(FILL(M, 18, ['如圖，CD 是 {⊙O} 的直徑，點 E 在圓上。',
                          '半徑有＿＿＿＿＿＿；直徑有＿＿＿＿；弦有＿＿＿＿＿＿＿＿；',
                          '劣弧 {arc(DE)} 對應的優弧是＿＿＿＿，劣弧 {arc(CE)} 對應的優弧是＿＿＿＿。'],
                  key='q18', w=3.2, hint_='優弧要用三個字母表示，例如 {arc(ABC)}。'))
    P.append(FILL(M, 19, ['如圖，O 為半圓的圓心，那麼 {arc(MP)} 所對的圓心角是＿＿＿＿，',
                          '{arc(QN)} 所對的圓心角是＿＿＿＿。'], key='q19', w=4.2, hint_='圓心角的頂點是 O。'))
    P.append(FILL(M, 20, [f'如圖，在 {{⊙O}} 中，{{arc(AB)=arc(CD)}}，{{∠1=45°}}，則 {{∠2=}}{SHORT}。'],
                  key='q20', w=3.2, hint_='同圓中，相等的弧所對的圓心角相等。'))
    P.append(FILL(M, 21, ['同圓中，已知 {arc(AB)} 所對的圓心角 {∠AOB=110°}，',
                          f'則 {{arc(AB)}} 所對的圓周角 {{∠C=}}{SHORT}。'], key='q21', w=3.2,
                  hint_='圓周角等於同弧所對圓心角的一半。'))
    P.append(FILL(M, 22, [f'如圖，AB 是 {{⊙O}} 的直徑，點 C 在圓上，則 {{∠ACB=}}{SHORT}°。'],
                  key='q22', w=3.0, hint_='直徑所對的圓周角是直角。'))

    P.append(heading('三、解答題（共 41 分）　要寫出詳細過程，答案化到最簡'))
    P.append(side_box(M, [
        P_('23．如圖，△ABC 三個頂點的座標分別為 {A(-4,1)}、{B(-2,4)}、{C(-1,1)}。'),
        P_('(1) 寫出 △ABC 關於原點 O 成中心對稱的 {△A_1B_1C_1} 的頂點座標；（3 分）'),
        hint('{(x,y)} 變成 {(-x,-y)}。'),
        P_('　{A(-4,1)}→{A_1}(＿＿,＿＿)　{B(-2,4)}→{B_1}(＿＿,＿＿)　{C(-1,1)}→{C_1}(＿＿,＿＿)'),
        P_('(2) 在圖中畫出 {△A_1B_1C_1}。（7 分）')], 'q23', w=5.6, pct=0.55))
    P.append(side_box(M, [
        P_('24．如圖，△OAB 繞點 O 按逆時針方向旋轉得到 △OCD。在這個旋轉過程中：'),
        P_('(1) 旋轉中心是點＿＿＿＿；（2 分）'),
        P_('(2) 旋轉角是 ∠＿＿＿＿（或 ∠＿＿＿＿）；（3 分）'),
        P_('(3) 旋轉方向是＿＿＿＿＿（填「順時針」或「逆時針」）；（2 分）'),
        P_('(4) 經過旋轉，點 A 變動到點＿＿＿＿，點 B 變動到點＿＿＿＿。（3 分）')], 'q24', w=4.2, pct=0.62))
    P.append(pbox([cut_tail(aside_layout(
        [P_('25．如圖，在 {⊙O} 中，{arc(AB)=arc(AC)}，{∠A=50°}，求 {∠B} 的度數。（10 分）')],
        [F(M, 'q25', 3.0)], main_pct=0.68, media=M)),
        frame([('① 同圓中，相等的弧所對的弦相等', '{arc(AB)=arc(AC)} → {AB=}＿＿＿＿'),
               ('② 等腰三角形兩底角相等', '{∠B=∠}＿＿＿＿'),
               ('③ 三角形內角和是 {180°}', '{∠B=}(180°－＿＿＿＿)÷2＝＿＿＿＿')])]))
    P.append(pbox([cut_tail(aside_layout(
        [P_('26．如圖，AB 是 {⊙O} 的直徑，弦 {CD⊥AB} 於點 E。若 {AE=2}，{CD=12}，求 {⊙O} 的半徑。（11 分）')],
        [F(M, 'q26', 3.0)], main_pct=0.68, media=M)),
        frame([('① 垂徑定理：CD 被平分', '{CE=}＿＿＿＿÷2＝＿＿＿＿'),
               ('② 設半徑為 r，連接 OC', '{OC=r}，{OE=r-}＿＿＿＿'),
               ('③ 在直角 △OCE 中用勾股定理', '{r^2}＝（{r}－＿＿）²＋＿＿²'),
               ('④ 展開、解方程', '')]),
        P_('')] + write_lines(2)))

    P.append(heading('B 部（共 18 分）', page_break_before=False))
    P.append(pbox([cut_tail(aside_layout(
        [P_('27．如圖，{⊙O} 的直徑 AB 與弦 CD 相交於點 E。若 {BE=2}，{AE=6}，{∠AED=45°}，求 CD 的長。（8 分）')],
        [F(M, 'q27', 3.2)], main_pct=0.68, media=M)),
        frame([('① 求半徑和 OE', '{AB=}＿＿，半徑 {r=}＿＿，{OE=r-BE=}＿＿'),
               ('② 作 {OF⊥CD} 於 F（垂徑定理：{CF=DF}）', '△OEF 是等腰直角三角形，{OF^2+EF^2=OE^2}，{OF=}＿＿'),
               ('③ 連接 OD，在直角 △ODF 中', '{DF^2=OD^2-OF^2=}＿＿，{DF=}＿＿'),
               ('④ 求 CD', '{CD=2DF=}＿＿＿＿')])]))
    P.append(pbox([cut_tail(aside_layout(
        [P_('28．如圖，將 △ABC 繞點 A 逆時針旋轉 {40°} 得到 △ADE，點 B 恰好落在 BC 上的點 D 處，連接 CE。（8 分）'),
         P_('(1) 求 {∠CDE} 的度數；（2 分）'),
         hint('{AB=AD}，△ABD 是等腰三角形；{∠ADE=∠B}。')],
        [F(M, 'q28', 4.4)], main_pct=0.56, media=M))] + write_lines(2) + [
        P_('(2) 若 AD 平分 {∠BAC}，求 {∠ADE} 的度數；（2 分）')] + write_lines(1) + [
        P_('(3) 在 (2) 的條件下，求證：{CD=CE}。（4 分）'),
        frame([('求 {∠ACB}', '{∠BAC=}＿＿°，{∠ACB=180°-∠B-∠BAC=}＿＿°'),
               ('{AC=AE}，{∠CAE=40°}', '{∠ACE=(180°-40°)÷2=}＿＿°'),
               ('求 {∠DCE}', '{∠DCE=∠ACB+∠ACE=}＿＿°'),
               ('求 {∠CED}', '{∠CED=180°-∠CDE-∠DCE=}＿＿°'),
               ('下結論', '{∠CDE=∠CED}，所以 {CD=CE}（等角對等邊）')])]))
    P.append(pbox([cut_tail(aside_layout(
        [P_('29．如圖，在 △ABC 中，D 是邊 AB 上一點（不與點 A、B 重合），{⊙O} 經過點 A、C、D。'
            '連接 OC、OD、CD，若 {∠DOC=140°}，{CD=CA}，求 {∠ADO} 的度數。（2 分）')],
        [F(M, 'q29', 3.6)], main_pct=0.62, media=M)),
        frame([('① 圓周角是圓心角的一半', '{∠DAC=frac(1,2)∠DOC=}＿＿°'),
               ('② {CD=CA}，等腰 △ACD', '{∠ADC=∠DAC=}＿＿°'),
               ('③ {OD=OC}，等腰 △ODC', '{∠ODC=(180°-140°)÷2=}＿＿°'),
               ('④ 相減', '{∠ADO=∠ADC-∠ODC=}＿＿°')])]))
    out = os.path.join(HERE, BASE + '_學生版.docx')
    print(build_docx(P, out, footer_text=FOOT, media=M))


# ================================ 教師答案版 ================================
# （題號, 答案, 解析與評分, 大測題號／調適處理／大班複習紙同類題）
DATA = [
    ('一', None, None, None),
    ('1', 'D', '摩天輪繞中心轉動。A、B、C 都是平移。', '大測 1；保留；複習紙 1'),
    ('2', 'A', 'A 是鏡射（翻轉）得到；B、C、D 分別是旋轉 {180°}、逆時針 {90°}、順時針 {90°}。',
     '大測 2；加強版加「不會翻轉」提示；複習紙 2'),
    ('3', 'C', '△ABC→△ADE：C 對應 E，{∠AED=∠ACB=70°}。', '大測 3；提示「對應角相等」；複習紙 3'),
    ('4', 'A', '{m=-2}，{-5} 的相反數 {n=5}，{P(-2,5)}。', '大測 4；提示＋先求 m、n；複習紙 4'),
    ('5', 'D', '{(-2,-3)}→{(2,3)}。', '大測 5；提示；複習紙 5'),
    ('6', 'B', "{A'(-2,-3)}、{B'(-3,0)}、{C'(-2,0)}：在 x 軸下方、y 軸左方（圖形轉 {180°}）。"
     'A 是對 y 軸翻、C 是對 x 軸翻、D 形狀不同。', '大測 6；提示先寫新座標；複習紙 6'),
    ('7', 'D', '等弧要在同圓或等圓中，且能完全重合；長度相等不一定是等弧。', '大測 7；保留；複習紙 7、8'),
    ('8', 'B', '最長的弦是直徑 12，半徑 6。', '大測 8；提示'),
    ('9', 'B', '垂徑定理：{CE=10÷2=5}。', '大測 9；提示；複習紙 9'),
    ('10', 'C', '{∠BOE=3×40°=120°}，{∠AOE=180°-120°=60°}。', '大測 10；提示兩步；複習紙 10'),
    ('11', 'C', 'A 頂點在圓上、B 頂點在圓內（不是圓心）、D 頂點在圓外。', '大測 11；提示；複習紙 11'),
    ('12', 'D', 'A 是圓心角；B 一邊不和圓再相交；C 頂點在圓內。', '大測 12；提示；複習紙 11'),
    ('13', 'C', '{∠ACB=frac(1,2)∠AOB=50°}。', '大測 13；提示；複習紙 13'),
    ('14', 'B', '對角互補：{∠ADC=180°-105°=75°}。', '大測 14；提示；複習紙 14'),
    ('二', None, None, None),
    ('15', 'C', '①繞 C 順時針轉 {90°} 得②（例：(3,5)→(6,2)，C 在 (3,2)）。', '大測 15；保留；複習紙 15'),
    ('16', '5', '{AC=AE}、{∠CAE=60°} → △ACE 等邊，{CE=AC=5}。', '大測 16；提示'),
    ('17', '不能', '同一直線上的三點不能作圓（不在同一直線上的三點確定一個圓）。', '大測 17；保留；複習紙 16'),
    ('18', '半徑 OC、OD；直徑 CD；弦 CD、CE、DE；{arc(DCE)}；{arc(CDE)}',
     '每格 2 分；弦漏寫直徑 CD 扣該格。優弧寫兩個字母不給分。', '大測 18；提示三個字母；複習紙 23'),
    ('19', '{∠MOP}；{∠QON}', '每格 2 分。寫成 {∠MQP} 等圓周角不給分。', '大測 19；提示；複習紙 18'),
    ('20', '{45°}', '{∠2=∠1=45°}。', '大測 20；提示'),
    ('21', '{55°}', '{110°÷2=55°}。', '大測 21；提示；複習紙 19、22'),
    ('22', '90', '直徑所對的圓周角是直角。', '大測 22；提示；複習紙 21'),
    ('三', None, None, None),
    ('23', '{A_1(4,-1)}、{B_1(2,-4)}、{C_1(1,-1)}',
     '(1) 每點 1 分。(2) 三點描對各 2 分、連線 1 分。', '大測 23；先寫座標後畫（順序對調）＋對照格；複習紙 24'),
    ('24', '(1) O　(2) {∠AOC}（或 {∠BOD}）　(3) 逆時針　(4) A→C，B→D',
     '(1) 2 分 (2) 3 分 (3) 2 分 (4) 每點 1.5 分。', '大測 24；填充框架；複習紙 25'),
    ('25', '{∠B=65°}',
     '{arc(AB)=arc(AC)} → {AB=AC}（3 分）；{∠B=∠C}（3 分）；{∠B=(180°-50°)÷2=65°}（4 分）。',
     '大測 25；三步框；複習紙 20'),
    ('26', '半徑 10',
     '{CE=6}（2 分）；設半徑 r，{OE=r-2}（2 分）；{r^2=(r-2)^2+6^2}（3 分）；'
     '{r^2=r^2-4r+4+36}，{4r=40}（2 分），{r=10}（2 分）。驗：{OE=8}，{8^2+6^2=100}。',
     '大測 26；四步框；複習紙 27'),
    ('B 部', None, None, None),
    ('27', '{CD=2sqrt(14)}',
     '{AB=8}，{r=4}，{OE=4-2=2}（2 分）；作 {OF⊥CD}，{∠OEF=45°} → {OF=EF}，{2OF^2=4}，{OF=sqrt(2)}（2 分）；'
     '{DF^2=16-2=14}，{DF=sqrt(14)}（2 分）；{CD=2sqrt(14)}（2 分）。',
     '大測 27；四步框（加強版建議只做 ①）'),
    ('28', '(1) {40°}　(2) {70°}　(3) 見右',
     '(1) {AB=AD}，{∠B=∠ADB=(180°-40°)÷2=70°}；{∠ADE=∠B=70°}；{∠CDE=180°-70°-70°=40°}。'
     '(2) {∠ADE=∠B=70°}（旋轉不改角）。'
     '(3) {∠BAC=80°}，{∠ACB=180°-70°-80°=30°}；{∠ACE=70°}；{∠DCE=100°}；{∠CED=180°-40°-100°=40°}'
     '＝{∠CDE} → {CD=CE}。',
     '大測 28；(1) 提示、(3) 填空式證明（加強版 (3) 不設）'),
    ('29', '{50°}',
     '{∠DAC=70°}（A 在優弧上）；{∠ADC=70°}；{∠ODC=20°}；{∠ADO=70°-20°=50°}。',
     '大測 29(1)①；四步框；②、(2) 本練習不設'),
]


def teacher():
    P = [masthead('初三數學', UNIT, '複習練習・教師答案版')]
    P.append(para('本卷供教師批改使用，不發給學生。題序與大測二原卷 1–29 一一對應（只改數字與圖）；'
                  '「（提示：…）」與步驟框＝調適方向建議特別卷加的同一款支援。', sz=22))
    w = [int(W * 0.07), int(W * 0.20), int(W * 0.47)]
    w.append(W - sum(w))
    rows = [{'hdr': True, 'cells': [{'p': [tight(para(h, bold=True, sz=21))], 'shd': GREY_FILL}
                                    for h in ('題號', '答案', '解析與評分', '大測題號／調適／複習紙')]}]
    for n_, a, why, src in DATA:
        if a is None:
            rows.append([{'p': [tight(para(n_ if n_ == 'B 部' else f'{n_}、', bold=True, sz=21))],
                          'span': 4, 'shd': GREY_FILL}])
            continue
        rows.append([[tight(para(n_, sz=21))],
                     [tight(para(nm(x), bold=True, sz=21)) for x in a.split('　')],
                     [tight(para(nm(why), sz=21))], [tight(para(src, sz=20))]])
    P.append(_tbl(rows, w, trailing_blank=False) + GAP)
    P.append(heading('使用說明', keep_next=True))
    for t in ['選擇題正確選項的位置與大測原卷全部錯開（14 題無一相同），學生背答案字母不會撞中。',
              '大班複習紙與大測原卷題型、題序幾乎一樣；本練習再換一組數字，可作第二輪練習或課堂逐題講解。',
              '第 29 題只出 (1)①；②（要作高再推算）及 (2)（證明）建議特別卷不設，本練習不練。',
              '圖形全部按題意重畫（黑白），角度、長度用座標核對與題目數據一致，見驗算檔。']:
        P.append(tight(para(nm(t), sz=21), line=300, after=40))
    out = os.path.join(HERE, BASE + '_教師答案版.docx')
    print(build_docx(P, out, footer_text=FOOT + '（教師答案版）'))


# ================================ 調適方向 ================================
# （題號, 考點（分）, 難點, 基本調適, 加強調適）
ADAPT = [
    ('A 部　一、選擇題（每題 2 分）', None, None, None, None),
    ('1', '旋轉的意義（生活例子）', '一步辨認', '保留', '保留'),
    ('2', '辨認旋轉後的圖形', '空間想像；C 是鏡射', '保留', '加「旋轉不會翻轉」提示'),
    ('3', '旋轉性質：對應角相等', '要先找對應頂點', '加提示「旋轉前後，對應角相等」', '同左＋圖上標 B→D、C→E'),
    ('4', '關於原點對稱的座標', '兩個字母、兩次變號', '加提示「(x, y) 變成 (−x, −y)」', '同左＋「先求 a＝＿，b＝＿」'),
    ('5', '關於原點對稱（讀圖）', '一步', '同第 4 題提示', '同左'),
    ('6', '座標乘以 −1＝轉 180°', '三點計算＋辨圖，兩步', '加「先寫 A′(＿,＿)、B′(＿,＿)、C′(＿,＿) 再選圖」',
     '同左'),
    ('7', '圓的概念辨析', '「等弧」的條件', '保留', '關鍵字「錯誤」加粗'),
    ('8', '最長的弦是直徑', '一步', '加提示「最長的弦是直徑」', '同左'),
    ('9', '垂徑定理', '要記定理', '加提示「垂直於弦的直徑平分這條弦」', '同左'),
    ('10', '等弧對等圓心角＋平角', '兩步', '加提示「相等的弧所對的圓心角相等；∠AOB＝180°」', '同左＋「∠BOE＝3×35°＝＿」'),
    ('11', '圓心角的定義', '辨認', '加提示「頂點在圓心」', '同左'),
    ('12', '圓周角的定義', '兩個條件', '加提示「頂點在圓上，兩邊都和圓相交」', '同左'),
    ('13', '圓周角定理', '找同弧', '加提示「圓周角是同弧所對圓心角的一半」', '同左'),
    ('14', '圓內接四邊形對角互補', '定理（見第四節第 1 點）', '加提示「對角互補（相加＝180°）」', '同左'),
    ('A 部　二、填空題（每格 2 分）', None, None, None, None),
    ('15', '找旋轉中心（網格）', '空間想像', '保留', '加提示「旋轉中心轉動時不會移動」'),
    ('16', '旋轉性質＋等邊三角形', '兩步', '加提示「AC＝AD，∠CAD＝60°，△ACD 是什麼三角形？」', '同左'),
    ('17', '不共線三點確定一個圓', '識記', '保留', '改三選一（1 個／2 個／無數個）'),
    ('18', '半徑、直徑、弦、優弧（5 格）', '格多；優弧要三個字母', '加提示「優弧用三個字母表示」；'
     '原卷「劣弧 弧BC」改用弧記號', '每格先填一個示範答案'),
    ('19', '弧所對的圓心角（2 格）', '半圓圖中線多', '加提示「圓心角的頂點是 O」', '同左'),
    ('20', '等弧對等圓心角', '一步', '加提示', '同左'),
    ('21', '圓周角＝圓心角的一半', '一步', '加提示（同第 13 題）', '同左'),
    ('22', '直徑所對的圓周角', '一步', '加提示「直徑所對的圓周角是直角」', '同左'),
    ('A 部　三、解答題', None, None, None, None),
    ('23', '中心對稱作圖＋寫座標（10）', '描點要準', '(2) 寫座標移到前面，加對照格「A(−4,−2)→A₁(＿,＿)」', '同左'),
    ('24', '旋轉三要素（10）', '用語；原卷 (1)–(3) 沒有橫線', '改填充框架：中心是點＿；旋轉角是∠＿；方向填順／逆時針；A→＿，B→＿',
     '同左＋方向改圈選'),
    ('25', '等弧→等弦→等腰→內角和（10）', '三步推理', '三步框（AB＝＿；∠B＝∠＿；∠B＝(180°−＿)÷2）', '同左，① 先填'),
    ('26', '垂徑定理＋勾股定理列方程（11）', '設 r、展開平方', '四步框（CE＝＿；OE＝r−＿；r²＝(r−2)²＋4²；解）',
     '同左＋展開式 (r−2)²＝r²−4r＋4 示範'),
    ('B 部（25 分）', None, None, None, None),
    ('27', '垂徑定理＋45°＋勾股（根式）（8）', '要自己作 OF⊥CD；根式', '四步框（半徑與 OE → OF → DF → CD）',
     '只做 ①（求 AB、半徑、OE）拿部分分'),
    ('28', '旋轉＋等腰三角形角度＋證明（8）', '(3) 是證明；(2) 條件其實留給 (3) 用', '(1) 加提示「AB＝AD；∠ADE＝∠B」；'
     '(3) 改填空式證明', '(3) 不設'),
    ('29', '圓周角＋等腰＋解三角形＋證明（9）', '全卷最難', '(1)① 加四步框；②、(2) 保留原題', '②、(2) 不設'),
]


def adapt_doc():
    P = [masthead('初三數學', '第一學段 大測二（2026-12-07，甲乙丙）', '調適方向')]
    P.append(para('供教師製作特別卷及安排考前複習用。依據：大測二原卷（29 題，A 部 95＋B 部 25＝120 分，80 分鐘）'
                  '及大班複習紙。做法沿用大測一特別卷：在原卷 docx 上直接改，保留校頭、題序、配分。', sz=22))

    P.append(heading('一、原卷總覽'))
    rows = [('範圍', '旋轉（旋轉的意義與性質、中心對稱、關於原點對稱的座標）；圓（基本概念、垂徑定理、'
                     '弧弦圓心角、圓周角、圓內接四邊形）'),
            ('分數分佈', '旋轉 44 分（1–6、15、16、23、24、28）；圓 76 分（其餘各題）'),
            ('難度層次', '識記或一步就有分：68 分（選擇 1、3–5、7–9、11–14；填空全部；解答 23、24）。'
                     '兩步以上：A 部 27 分（2、6、10、25、26）；B 部 25 分（27–29，要作輔助線或證明）。'),
            ('與複習紙的關係', '大班複習紙 27 題與原卷題型、題序幾乎一樣，多題只換數字（例：複習紙 27＝原卷 26 換數）。'
                          '學生做熟複習紙＝大致熟悉原卷；本次複習練習再換一組數字作第二輪。')]
    w1 = int(W * 0.18)
    P.append(grid([('項目', '內容')] + rows, [w1, W - w1], sz=21))

    P.append(heading('二、整體方向'))
    for t in ['A 部是主戰場：68 分「一步題」只要配一句提示（性質名稱或公式）就可以拿分；'
              '25、26 兩題加步驟框，再多 21 分可爭取。',
              '提示只寫「用哪一條性質」，不寫數字答案；步驟框只拆步驟、留空格，不代入結果（與大測一特別卷「（提示：…）」同款）。',
              '分兩級：「基本調適」給所有考特別卷的學生；「加強調適」給支援需求較高的學生（相當於大測一的 A／B 兩份）。',
              'B 部：27、28(1)(2) 加框可拿部分分；28(3)、29②、29(2) 屬證明或綜合推算，加強調適建議不設。'
              '不設題的分數如何處理（照原卷總分不計／撥回 A 部），請科任決定。']:
        P.append(tight(para('・' + t, sz=22), line=310, after=40))

    P.append(heading('三、逐題調適建議'))
    w = [int(W * 0.07), int(W * 0.21), int(W * 0.18), int(W * 0.29)]
    w.append(W - sum(w))
    rows = [{'hdr': True, 'cells': [{'p': [tight(para(h, bold=True, sz=20))], 'shd': GREY_FILL}
                                    for h in ('題號', '考點', '難點', '基本調適', '加強調適')]}]
    for n_, a, b, c, d in ADAPT:
        if a is None:
            rows.append([{'p': [tight(para(n_, bold=True, sz=20))], 'span': 5, 'shd': GREY_FILL}])
            continue
        rows.append([[tight(para(x, sz=20), line=270, after=10)] for x in (n_, a, b, c, d)])
    P.append(_tbl(rows, w, trailing_blank=False) + GAP)

    P.append(heading('四、待確認事項'))
    for t in ['抽離進度：圓內接四邊形（第 14 題）、弧弦圓心角（第 10、20、25 題）在抽離教案中未排或排在 12 月之後'
              '（乙班內接四邊形 2027-01-04 才教完）。如抽離學生未學過，以上各題的提示要把性質寫完整，'
              '或在考前複習補一節。',
              '垂徑定理（第 9、26、27 題）：抽離教案只有乙班有教；如有丙班學生考特別卷，第 26、27 題建議改用加強調適。',
              '特別卷要分 A／B 兩級還是一份；B 部不設題的分數處理。',
              '原卷小問題（可轉告出卷老師）：① 第 2 頁頁尾印成「第 3 頁」；② 第 18 題「劣弧 弧BC」重複且未用弧記號；'
              '③ 第 24 題 (1)–(3) 沒有作答橫線；④ 第 28(2)「AD 平分∠BAC」對 (2) 不需要'
              '（∠ADE＝∠B 由旋轉直接得 75°），這個條件實際是給 (3) 用（∠C＝45° 才能證 CD＝CE），建議寫成「(3) 在 (2) 的條件下」。',
              '已出配套《複習練習_初三數學大測二》（學生版＋教師答案版）：題序 1–29 對應原卷，'
              '特別卷建議加提示的位置印同一款提示，學生考前先熟悉支援的樣子。']:
        P.append(tight(para('・' + t, sz=22), line=310, after=40))
    out = os.path.join(HERE, '調適方向_初三數學大測二.docx')
    print(build_docx(P, out, footer_text='初三數學．大測二調適方向'))


# ================================ 座標核對 ================================
def ang(v, a, b):
    ux, uy = a[0] - v[0], a[1] - v[1]
    wx, wy = b[0] - v[0], b[1] - v[1]
    c = (ux * wx + uy * wy) / (math.hypot(ux, uy) * math.hypot(wx, wy))
    return math.degrees(math.acos(max(-1, min(1, c))))


def dist(a, b):
    return math.hypot(a[0] - b[0], a[1] - b[1])


def verify():
    O = (0.0, 0.0)
    print(f'3  ∠ACB {ang(G3_C, G3_A, G3_B):.1f}  ∠AED {ang(G3_E, G3_A, G3_D):.1f}  旋轉角 {ang(G3_A, G3_B, G3_D):.1f}')
    print(f'16 ∠CAE {ang(G16_A, G16_C, G16_E):.1f}  AC {dist(G16_A, G16_C):.3f}  CE {dist(G16_C, G16_E):.3f}  '
          f'E 在 C 右邊 {G16_E[0] > G16_C[0]}')
    print(f'24 ∠AOC {ang(G24_O, G24_A, G24_C):.1f}  ∠BOD {ang(G24_O, G24_B, G24_D):.1f}  C 在 A 左上 '
          f'{G24_C[0] < G24_A[0]}')
    q = {k: pol(d) for k, d in {'A': 180, 'B': 0, 'C': 40, 'D': 80, 'E': 120}.items()}
    print(f'10 ∠COD {ang(O, q["C"], q["D"]):.1f}  ∠BOC {ang(O, q["B"], q["C"]):.1f}  ∠DOE {ang(O, q["D"], q["E"]):.1f}  '
          f'∠AOE {ang(O, q["A"], q["E"]):.1f}')
    q = {k: pol(d) for k, d in {'A': 210, 'B': 310, 'C': 90}.items()}
    print(f'13 ∠AOB {ang(O, q["A"], q["B"]):.1f}  ∠ACB {ang(q["C"], q["A"], q["B"]):.1f}')
    q = {k: pol(d) for k, d in {'A': 165, 'B': 90, 'C': 15, 'D': 270}.items()}
    print(f'14 ∠ABC {ang(q["B"], q["A"], q["C"]):.1f}  ∠ADC {ang(q["D"], q["A"], q["C"]):.1f}')
    t1, t2, c = [(3, 3), (3, 5), (4, 3)], [(4, 2), (6, 2), (4, 1)], (3, 2)
    print(f'15 繞 C 順時針 90°：{[tuple(round(v, 6) for v in rot(p, c, -90)) for p in t1]} vs {t2}')
    q = {k: pol(d) for k, d in {'A': 10, 'B': 55, 'C': 120, 'D': 165}.items()}
    print(f'20 ∠AOB {ang(O, q["A"], q["B"]):.1f}  ∠COD {ang(O, q["C"], q["D"]):.1f}')
    q = {k: pol(d) for k, d in {'A': 215, 'B': 325, 'C': 100}.items()}
    print(f'21 ∠AOB {ang(O, q["A"], q["B"]):.1f}  ∠ACB {ang(q["C"], q["A"], q["B"]):.1f}')
    q = {k: pol(d) for k, d in {'A': 90, 'B': 220, 'C': 320}.items()}
    print(f'25 ∠A {ang(q["A"], q["B"], q["C"]):.1f}  ∠B {ang(q["B"], q["A"], q["C"]):.1f}  '
          f'AB {dist(q["A"], q["B"]):.4f} AC {dist(q["A"], q["C"]):.4f}')
    s = math.degrees(math.asin(0.8))
    A, B, C, D, E = (0, 10), (0, -10), pol(s, 10), pol(180 - s, 10), (0, 8)
    print(f'26 r=10：AE {dist(A, E):.2f}  CD {dist(C, D):.2f}  CE {dist(C, E):.2f}  ∠CEA {ang(E, C, A):.1f}；'
          f'CD/2=5 時第 9 題 CE＝5')
    g = G27
    print(f'27 D、C 在圓上 {dist(O, g["D"]):.4f} {dist(O, g["C"]):.4f}  ∠AED {ang(g["E"], g["A"], g["D"]):.1f}  '
          f'CD {dist(g["C"], g["D"]):.4f}  2√14 {2 * math.sqrt(14):.4f}')
    print(f'28 D 在 BC 上 {abs(G28_D[1]) < 1e-9}  ∠B {ang(G28_B, G28_A, G28_C):.1f}  ∠BAC {ang(G28_A, G28_B, G28_C):.1f}  '
          f'∠CDE {ang(G28_D, G28_C, G28_E):.1f}  ∠ADE {ang(G28_D, G28_A, G28_E):.1f}  ∠DCE {ang(G28_C, G28_D, G28_E):.1f}  '
          f'CD {dist(G28_C, G28_D):.4f} CE {dist(G28_C, G28_E):.4f}  AD 平分 {ang(G28_A, G28_B, G28_D):.1f}/'
          f'{ang(G28_A, G28_D, G28_C):.1f}')
    p = {k: pol(d) for k, d in G29.items()}
    print(f'29 ∠DOC {ang(O, p["D"], p["C"]):.1f}  CD {dist(p["C"], p["D"]):.4f} CA {dist(p["C"], p["A"]):.4f}  '
          f'∠DAC {ang(p["A"], p["D"], p["C"]):.1f}  ∠ADC {ang(p["D"], p["A"], p["C"]):.1f}  '
          f'∠ODC {ang(p["D"], O, p["C"]):.1f}  ∠ADO {ang(p["D"], p["A"], O):.1f}')


if __name__ == '__main__':
    if '--verify' in sys.argv:
        verify()
    else:
        os.makedirs(FIG, exist_ok=True)
        adapt_doc()
        student()
        teacher()
