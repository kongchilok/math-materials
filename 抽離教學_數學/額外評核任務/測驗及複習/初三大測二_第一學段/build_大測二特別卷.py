# -*- coding: utf-8 -*-
"""大測二特別卷：在原卷 docx 副本上直接加提示／步驟框（保留校頭、題序、配分、原圖）。

  基本調適＝40 分：4、9、10、13、14、16、21、22（各 2）＋23(2)（3）＋25（10）＋26（11）
  螢光加碼＝10 分：24（10）——黃色螢光標示，需要 50 分版就整段保留，40 分版刪掉螢光段即可。

依據：調適方向_初三數學大測二.docx 第三節「基本調適」欄。
執行：python build_大測二特別卷.py
"""
import os
import sys
import shutil
import zipfile

from lxml import etree

sys.path.insert(0, os.path.join(os.path.expanduser('~'), '.claude', 'skills', '_shared-math-docx'))
from omml_core import text_to_segments, esc  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '26-27_初三甲乙丙_第一學段_數學科_大測二_原卷.docx')
OUT = os.path.join(HERE, '26-27_初三甲乙丙_第一學段_數學科_大測二_特別卷(基本40分＋螢光10分).docx')

WNS = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
MNS = 'http://schemas.openxmlformats.org/officeDocument/2006/math'
W = '{%s}' % WNS
M = '{%s}' % MNS


def run_rpr(hl):
    h = '<w:highlight w:val="yellow"/>' if hl else ''
    return f'<w:rPr><w:rFonts w:eastAsia="新細明體" w:hint="eastAsia"/>{h}<w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr>'


def math_rpr(hl):
    h = '<w:highlight w:val="yellow"/>' if hl else ''
    return (f'<w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/>{h}'
            '<w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr>')


def para_xml(text, hl=False, left=480, right=0):
    """一段：文字＋{數學} 混排，沿用原卷的 12pt、1.5 倍行距、新細明體。"""
    runs = []
    for kind, val in text_to_segments(text):
        if kind == 't':
            runs.append(f'<w:r>{run_rpr(hl)}<w:t xml:space="preserve">{esc(val)}</w:t></w:r>')
        else:  # OMML：每個 m:r 補上字級（和螢光）
            runs.append(val.replace('<m:r>', '<m:r>' + math_rpr(hl)))
    return (f'<w:p xmlns:w="{WNS}" xmlns:m="{MNS}"><w:pPr><w:spacing w:line="360" w:lineRule="auto"/>'
            f'<w:ind w:left="{left}" w:right="{right}"/><w:rPr><w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr></w:pPr>'
            + ''.join(runs) + '</w:p>')


B = '＿＿＿'
# （錨點：該段開頭文字, [加在其後的段落], 螢光?, 分數）
EDITS = [
    ('4．若點', ['（提示：點 {(x,y)} 關於原點對稱的點是 {(-x,-y)}）'], False, 2),
    ('9．如圖，AB', ['（提示：垂直於弦的直徑平分這條弦）'], False, 2),
    ('10．如圖', ['（提示：相等的弧所對的圓心角相等；{∠AOB=180°}）'], False, 2),
    ('13．如圖', ['（提示：同弧所對的圓周角是圓心角的一半）'], False, 2),
    ('14．如圖', ['（提示：圓內接四邊形的對角互補，即對角相加等於 {180°}）'], False, 2),
    ('若線段AC', [('（提示：{AC=AD}，{∠CAD=60°}）', 5800)], False, 2),
    ('則弧AB所對的圓周角', ['（提示：同弧所對的圓周角是圓心角的一半）'], False, 2),
    ('22．如圖', ['（提示：直徑所對的圓周角是直角）'], False, 2),
    ('(2) 寫出', [('（提示：關於原點對稱，橫座標、縱座標都變成相反數）', 3400),
                 (f'{{A(-4,-2)}} → {{A_1}}（{B}，{B}）', 3400),
                 (f'{{B(-3,-4)}} → {{B_1}}（{B}，{B}）', 3400),
                 (f'{{C(-1,-1)}} → {{C_1}}（{B}，{B}）', 3400)], False, 3),
    ('(3)旋轉方向是', [f'(1) 旋轉中心是點 {B}；　(2) 旋轉角是 ∠{B}（或 ∠{B}）；',
                    f'(3) 旋轉方向是 {B} 時針（填「順」或「逆」）；',
                    f'(4) 點 A 變到點 {B}，點 B 變到點 {B}。'], True, 10),
    ('25．如圖', [f'① ∵ {{arc(AB)=arc(AC)}}，∴ AB＝{B}（相等的弧所對的弦相等）',
                 f'② ∴ △ABC 是等腰三角形，{{∠B=∠}}{B}',
                 f'③ {{∠B=}}（{{180°-}}{B}）{{÷2=}}{B}'], False, 10),
    ('若AE=2', [f'① ∵ AB 是直徑，AB⊥CD，∴ CE＝{{frac(1,2)}}CD＝{B}（垂徑定理）',
                f'② 設半徑為 r，則 OC＝r，OE＝r－{B}',
                '③ 在 Rt△OCE 中，{OC^2=OE^2+CE^2}，即 {r^2=(r-2)^2+CE^2}',
                f'④ 解方程，得 r＝{B}'], False, 11),
]


def ptext(p):
    return ''.join(t.text or '' for t in p.iter(W + 't', M + 't')
                   if not any(a.tag == W + 'txbxContent' for a in t.iterancestors()))


def main():
    with zipfile.ZipFile(SRC) as z:
        items = {n: z.read(n) for n in z.namelist()}
    root = etree.fromstring(items['word/document.xml'])
    body = root.find(W + 'body')
    base = extra = 0
    for anchor, lines, hl, marks in EDITS:
        hits = [p for p in body if p.tag == W + 'p' and ptext(p).startswith(anchor)]
        if len(hits) != 1:
            raise SystemExit(f'錨點「{anchor}」找到 {len(hits)} 段')
        ref = hits[0]
        for ln in lines:
            ln, right = ln if isinstance(ln, tuple) else (ln, 0)
            new = etree.fromstring(para_xml(ln, hl, right=right))
            ref.addnext(new)
            ref = new
        if hl:
            extra += marks
        else:
            base += marks
    assert (base, extra) == (40, 10), (base, extra)
    # 加了提示後全卷變 5 版：校頭「全卷共 4版」跟著改
    head = [p for p in body if p.tag == W + 'p' and ptext(p).startswith('(全卷共')][0]
    t4 = [t for t in head.iter(W + 't') if t.text == ' 4']
    assert len(t4) == 1
    t4[0].text = ' 5'
    items['word/document.xml'] = etree.tostring(root, xml_declaration=True, encoding='UTF-8', standalone=True)
    tmp = OUT + '._tmp'
    with zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as z:
        for n, d in items.items():
            z.writestr(n, d)
    shutil.move(tmp, OUT)
    print(f'OK 基本 {base} 分＋螢光 {extra} 分 → {OUT}')


if __name__ == '__main__':
    main()
