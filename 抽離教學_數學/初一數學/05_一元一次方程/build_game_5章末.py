# -*- coding: utf-8 -*-
"""build_game_5章末.py — 初一第五章〈一元一次方程〉章末複習 課堂互動遊戲（投影版）＋講義紀錄表。

題庫只在這裡改一次（由 講義練習_5章末_複習_融合版 改寫：刪去全部文字應用題〔原第 4、7、8、10 題〕，
另加多幾題簡單題）。
執行：
  python build_game_5章末.py            只驗算（sympy），驗算表印到 stdout
  python build_game_5章末.py --inject   驗算通過後：題庫注入投影版 HTML，並出講義紀錄表 docx
選項次序在這裡定死（投影版與紀錄表的 ①②③④ 完全一致），學生可以在紙上圈號碼。
"""
import io, json, random, re, sys
from pathlib import Path
import sympy as sp

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
HERE = Path(__file__).resolve().parent
a, x, y = sp.symbols('a x y')
NS = dict(a=a, x=x, y=y)
CIRC = '①②③④'

# 記法同 build_game_5.2-2.py：$…$ 數學式；F(p,q) 分數；[[步驟]] 解說字卡；<br> 題目換行。
YN = ['是', '不是']
LINES = ['第 1 行', '第 2 行', '第 3 行', '沒有錯']
PROP = ['兩邊都加 3', '兩邊都減 3', '兩邊都乘 3', '兩邊都除以 3']
LEVELS = [
 {'key': '認識方程', 'short': '認識', 'sec': '對應原練習第 1、2 題',
  'steps': ['等號', '一元', '一次', '代入'],
  'tips': ['有等號才是方程', '只有一個未知數', '未知數的次數是 1', '代入看兩邊是否相等'],
  'rule': '一元一次方程：有等號、只有一個未知數、未知數的次數是 1。',
  'qs': [
   {'id': '1a', 't': 'mc', 'core': 1, 'ask': '哪一個是方程？', 'q': '方程：含有未知數的等式', 'a': '$2x+1=7$',
    'o': ['$2x+1$', '$5+3=8$', '$3x-5$'],
    'why': '[[等號]] $2x+1$、$3x-5$ 沒有等號；$5+3=8$ 沒有未知數。只有 $2x+1=7$ 是方程。',
    'chk': ('manual', '2x+1 與 3x-5 無等號；5+3=8 無未知數')},
   {'id': '1b', 't': 'mc', 'core': 1, 'ask': '哪一個是一元一次方程？', 'q': '一元一次方程', 'a': '$F(x,3)=4$',
    'o': ['$x^2=9$', '$x+y=5$', '$2x-1$'],
    'why': '[[一次]] $x^2=9$ 的次數是 2。[[一元]] $x+y=5$ 有兩個未知數。[[等號]] $2x-1$ 沒有等號。',
    'chk': ('manual', 'x^2=9 二次；x+y=5 二元；2x-1 無等號')},
   {'id': '1c', 't': 'yn', 'yl': YN, 'core': 1, 'ask': '$x=3$ 是不是這個方程的解？', 'q': '$2x+1=7$', 'a': '是',
    'why': '[[代入]] 左邊 $2×3+1=7$，右邊 $7$。兩邊相等，所以 $x=3$ 是解。',
    'chk': ('root', '2x+1=7', 3)},
   {'id': '1d', 't': 'yn', 'yl': YN, 'ask': '$x=2$ 是不是這個方程的解？', 'q': '$3x-1=4$', 'a': '不是',
    'why': '[[代入]] 左邊 $3×2-1=5$，右邊 $4$。$5$ 不等於 $4$，所以 $x=2$ 不是解。',
    'chk': ('root', '3x-1=4', 2)},
   {'id': '1e', 't': 'mc', 'core': 1, 'opts': PROP, 'ask': '這是因為……', 'q': '由 $F(1,3)x=6$ 得 $x=18$',
    'a': '兩邊都乘 3',
    'why': '等式的性質 2：兩邊乘同一個數，等式仍然成立。$F(1,3)x×3=x$，$6×3=18$。',
    'chk': ('prop', 'F(1,3)x=6', 'x=18', '兩邊都乘 3')},
   {'id': '1f', 't': 'mc', 'opts': PROP, 'ask': '這是因為……', 'q': '由 $x-3=8$ 得 $x=11$', 'a': '兩邊都加 3',
    'why': '等式的性質 1：兩邊加同一個數，等式仍然成立。$x-3+3=x$，$8+3=11$。',
    'chk': ('prop', 'x-3=8', 'x=11', '兩邊都加 3')},
  ]},
 {'key': '解簡單方程', 'short': '解方程', 'sec': '對應原練習第 3、5(1) 題',
  'steps': ['括', '移', '合', '化'],
  'tips': ['去括號', '移過等號要變號', '合併同類項', '除以 $x$ 的係數'],
  'rule': '沒有分母就從「括」開始，沒有括號就從「移」開始。移過等號要變號。',
  'qs': [
   {'id': '2a', 't': 'mc', 'core': 1, 'ask': '$x$ ＝ ？', 'q': '$x+5=12$', 'a': '$7$',
    'o': ['$17$', '$-7$', '$F(12,5)$'],
    'why': '[[移]] $+5$ 移到右邊變 $-5$：$x=12-5$，$x=7$。',
    'chk': ('solve', 'x+5=12', 'x')},
   {'id': '2b', 't': 'mc', 'core': 1, 'ask': '$x$ ＝ ？', 'q': '$3x=-12$', 'a': '$-4$',
    'o': ['$4$', '$-9$', '$-36$'],
    'why': '[[化]] 兩邊除以 3：$x=-12÷3=-4$。',
    'chk': ('solve', '3x=-12', 'x')},
   {'id': '2c', 't': 'mc', 'core': 1, 'ask': '$x$ ＝ ？', 'q': '$3x+4=19$', 'a': '$5$',
    'o': ['$F(23,3)$', '$15$', '$-5$'],
    'why': '[[移]] $3x=19-4$　[[合]] $3x=15$　[[化]] 兩邊除以 3：$x=5$。',
    'chk': ('solve', '3x+4=19', 'x')},
   {'id': '2d', 't': 'mc', 'core': 1, 'ask': '$x$ ＝ ？', 'q': '$5x-3=2x+9$', 'a': '$4$',
    'o': ['$2$', '$-4$', '$12$'],
    'why': '[[移]] $5x-2x=9+3$（$-3$ 移過去變 $+3$）　[[合]] $3x=12$　[[化]] $x=4$。'
           '寫成 $9-3$ 就會錯得 $x=2$。',
    'chk': ('solve', '5x-3=2x+9', 'x')},
   {'id': '2e', 't': 'mc', 'core': 1, 'ask': '去括號後是哪一個？', 'q': '$-2(x-3)$', 'a': '$-2x+6$',
    'o': ['$-2x-6$', '$-2x-3$', '$2x+6$'],
    'why': '[[括]] $-2$ 乘括號內每一項：$-2×x=-2x$，$-2×(-3)=+6$。負負得正。',
    'chk': ('expand', '-2(x-3)')},
   {'id': '2f', 't': 'mc', 'core': 1, 'ask': '$x$ ＝ ？', 'q': '$2(x-1)=x+4$', 'a': '$6$',
    'o': ['$5$', '$3$', '$-6$'],
    'why': '[[括]] $2x-2=x+4$　[[移]] $2x-x=4+2$　[[化]] $x=6$。'
           '2 要乘括號內每一項，寫成 $2x-1$ 會錯得 $x=5$。',
    'chk': ('solve', '2(x-1)=x+4', 'x')},
   {'id': '2g', 't': 'mc', 'ask': '$x$ ＝ ？', 'q': '$-F(1,2)x=4$', 'a': '$-8$',
    'o': ['$-2$', '$8$', '$2$'],
    'why': '[[化]] 兩邊乘 $-2$：$x=4×(-2)=-8$。係數是 $-F(1,2)$，連負號一起化。',
    'chk': ('solve', '-F(1,2)x=4', 'x')},
   {'id': '2h', 't': 'mc', 'ask': '$x$ ＝ ？', 'q': '$4x-5=2(x-4)$', 'a': '$-F(3,2)$',
    'o': ['$F(3,2)$', '$F(1,2)$', '$-6$'],
    'why': '[[括]] $4x-5=2x-8$　[[移]] $4x-2x=-8+5$　[[合]] $2x=-3$　[[化]] $x=-F(3,2)$。',
    'chk': ('solve', '4x-5=2(x-4)', 'x')},
  ]},
 {'key': '去分母與找錯', 'short': '去分母', 'sec': '對應原練習第 5(2)(3)、6 題與錯誤對比表',
  'steps': ['分', '括', '移', '化'],
  'tips': ['兩邊乘分母的最小公倍數', '分子是多項式要加括號', '移過等號要變號', '合併後除以係數'],
  'rule': '去分母：兩邊乘分母的最小公倍數，沒有分母的項也要乘；分子是多項式要加括號。',
  'qs': [
   {'id': '3a', 't': 'mc', 'core': 1, 'ask': '$x$ ＝ ？', 'q': '$F(x,2)=3$', 'a': '$6$',
    'o': ['$F(3,2)$', '$5$', '$1$'],
    'why': '[[分]] 兩邊乘 2：$x=3×2=6$。',
    'chk': ('solve', 'F(x,2)=3', 'x')},
   {'id': '3b', 't': 'mc', 'core': 1, 'ask': '兩邊乘 6 之後是哪一個？', 'q': '$F(x,2)-1=F(x,3)$', 'a': '$3x-6=2x$',
    'o': ['$3x-1=2x$', '$2x-6=3x$', '$3x-6=x$'],
    'why': '[[分]] $F(x,2)×6=3x$，$1×6=6$，$F(x,3)×6=2x$。沒有分母的 $1$ 也要乘 6。',
    'chk': ('eqv', 'F(x,2)-1=F(x,3)')},
   {'id': '3c', 't': 'mc', 'core': 1, 'ask': '$x$ ＝ ？', 'q': '$F(2x,3)-F(x,2)=1$', 'a': '$6$',
    'o': ['$1$', '$-6$', '$3$'],
    'why': '[[分]] 兩邊乘 6：$4x-3x=6$　[[化]] $x=6$。右邊的 $1$ 也要乘 6，否則會錯得 $x=1$。',
    'chk': ('solve', 'F(2x,3)-F(x,2)=1', 'x')},
   {'id': '3d', 't': 'mc', 'ask': '$x$ ＝ ？', 'q': '$F(x+1,2)-F(2x-1,3)=1$', 'a': '$-1$',
    'o': ['$1$', '$-4$', '$5$'],
    'why': '[[分]] $3(x+1)-2(2x-1)=6$　[[括]] $3x+3-4x+2=6$　[[移]] $3x-4x=6-3-2$　[[化]] $-x=1$，$x=-1$。',
    'chk': ('solve', 'F(x+1,2)-F(2x-1,3)=1', 'x')},
   {'id': '3e', 't': 'mc', 'core': 1, 'long': 1, 'opts': LINES, 'ask': '哪一行出錯？',
    'q': '解 $F(x,2)-F(x-1,3)=1$<br>第 1 行　$3x-2x-2=6$<br>第 2 行　$x-2=6$<br>第 3 行　$x=8$', 'a': '第 1 行',
    'why': '[[括]] 分子 $x-1$ 要加括號：$-2(x-1)=-2x+2$。正確：$3x-2x+2=6$，$x=4$。',
    'chk': ('wrong', 'F(x,2)-F(x-1,3)=1', ['3x-2x-2=6', 'x-2=6', 'x=8'])},
   {'id': '3f', 't': 'mc', 'long': 1, 'opts': LINES, 'ask': '哪一行出錯？',
    'q': '解 $5x-3=2x+9$<br>第 1 行　$5x-2x=9+3$<br>第 2 行　$3x=12$<br>第 3 行　$x=4$', 'a': '沒有錯',
    'why': '[[移]] $2x$ 移到左邊變 $-2x$，$-3$ 移到右邊變 $+3$。[[化]] $12÷3=4$。每一行都對。',
    'chk': ('wrong', '5x-3=2x+9', ['5x-2x=9+3', '3x=12', 'x=4'])},
   {'id': '3g', 't': 'mc', 'long': 1, 'opts': LINES, 'ask': '哪一行出錯？',
    'q': '解 $3x+2=x-6$<br>第 1 行　$3x-x=-6-2$<br>第 2 行　$2x=-8$<br>第 3 行　$x=-6$', 'a': '第 3 行',
    'why': '[[移]] 第 1 行對；第 2 行 $2x=-8$ 也對。[[化]] 要兩邊除以 2：$x=-4$，不是把 $-8$ 加 2。',
    'chk': ('wrong', '3x+2=x-6', ['3x-x=-6-2', '2x=-8', 'x=-6'])},
   {'id': '3h', 't': 'mc', 'ask': '$a$ ＝ ？', 'q': '已知 $x=-1$ 是方程 $2x+a=3$ 的解。', 'a': '$5$',
    'o': ['$1$', '$-5$', '$3$'],
    'why': '代入 $x=-1$：$-2+a=3$。[[移]] $a=3+2$，$a=5$。',
    'chk': ('param', '2x+a=3', -1, 'a')},
  ]},
]


# ---------------------------------------------------------------- 驗算
def E(s):
    s = s.replace('^', '**').replace('×', '*').replace('÷', '/')
    s = re.sub(r'F\(([^,()]+),([^()]+)\)', r'((\1)/(\2))', s)
    s = re.sub(r'(\d)([a-z(])', r'\1*\2', s)
    s = re.sub(r'([a-z)])([a-z(])', r'\1*\2', s)
    return sp.sympify(s, locals=NS, rational=True)


def EQ(s):
    l, r = s.split('=')
    return E(l), E(r)


def strip(t):
    return t.replace('$', '')


def sols(s, v=x):
    l, r = EQ(s)
    return set(sp.solve(sp.Eq(l, r), v))


def verify():
    rows, bad = [], []
    for L in LEVELS:
        for Q in L['qs']:
            k, ok, note = Q['chk'], False, ''
            if k[0] == 'manual':
                ok, note = True, '人工核對：' + k[1]
            elif k[0] == 'root':
                l, r = EQ(k[1])
                truth = sp.simplify(l.subs(x, k[2]) - r.subs(x, k[2])) == 0
                ok = (Q['a'] == '是') == truth
                note = f'代入 x={k[2]}：左 {l.subs(x, k[2])}，右 {r.subs(x, k[2])}'
            elif k[0] == 'prop':
                l, r = EQ(k[1]); l2, r2 = EQ(k[2])
                n = 3
                op = {'兩邊都加 3': lambda e: e + n, '兩邊都減 3': lambda e: e - n,
                      '兩邊都乘 3': lambda e: e * n, '兩邊都除以 3': lambda e: e / n}
                hits = [o for o, f in op.items() if sp.simplify(f(l) - l2) == 0 and sp.simplify(f(r) - r2) == 0]
                ok = hits == [Q['a']]
                note = f'{k[1]} → {k[2]}：符合的運算 {hits}'
            elif k[0] == 'solve':
                v = NS[k[2]]
                s0 = sols(k[1], v)
                ans = E(strip(Q['a']))
                ds = [E(strip(o)) for o in Q['o']]
                ok = s0 == {ans} and all(d != ans for d in ds)
                note = f'{k[2]}={sp.sstr(ans)}；干擾項 ' + '、'.join(sp.sstr(d) for d in ds)
            elif k[0] == 'expand':
                ref = sp.expand(E(k[1]))
                ok = sp.expand(E(strip(Q['a']))) == ref and all(sp.expand(E(strip(o))) != ref for o in Q['o'])
                note = f'展開 {ref}'
            elif k[0] == 'eqv':          # 去分母後：與原方程同解；干擾項都不同解
                s0 = sols(k[1])
                ds = [sols(strip(o)) for o in Q['o']]
                ok = sols(strip(Q['a'])) == s0 and all(d != s0 for d in ds)
                note = f'原方程解 x={",".join(map(sp.sstr, s0))}；干擾項解 ' + '、'.join(
                    ','.join(map(sp.sstr, d)) or '無' for d in ds)
            elif k[0] == 'wrong':
                s0 = sols(k[1])
                first = next((i for i, ln in enumerate(k[2]) if sols(ln) != s0), None)
                exp = LINES[first] if first is not None else '沒有錯'
                ok = Q['a'] == exp
                note = f'原方程解 {s0}；各行解 ' + '、'.join(sp.sstr(sols(ln)) for ln in k[2]) + f'→ {exp}'
            elif k[0] == 'param':
                l, r = EQ(k[1])
                s_ = sp.solve(sp.Eq(l.subs(x, k[2]), r.subs(x, k[2])), NS[k[3]])
                ok = s_ == [E(strip(Q['a']))] and all(E(strip(o)) != s_[0] for o in Q['o'])
                note = f'代入 x={k[2]} 得 {k[3]}={s_}'
            if Q['t'] == 'mc' and 'o' in Q and (Q['a'] in Q['o'] or len(set(Q['o'])) != len(Q['o'])):
                ok = False; note += '；選項重複'
            if 'opts' in Q and Q['a'] not in Q['opts']:
                ok = False; note += '；答案不在選項內'
            rows.append((Q['num'], Q['id'], '★' if Q.get('core') else '',
                         strip(Q.get('ask', '')) + ' ' + strip(Q['q']).replace('<br>', '／'),
                         strip(Q['a']), note, 'PASS' if ok else 'FAIL'))
            if not ok:
                bad.append(Q['id'])
    return rows, bad


def finalize():
    n = 0
    pos_count = [0, 0, 0, 0]
    for L in LEVELS:
        for Q in L['qs']:
            n += 1
            Q['num'] = n
            if Q['t'] == 'yn':
                Q['opts'] = Q['yl']
            elif 'opts' in Q:
                pos_count[Q['opts'].index(Q['a'])] += 1
            else:
                p = (n + len(Q['id'])) % 4
                while pos_count[p] > min(pos_count):
                    p = (p + 1) % 4
                pos_count[p] += 1
                rest = Q['o'][:]
                random.Random(Q['id']).shuffle(rest)
                Q['opts'] = rest[:p] + [Q['a']] + rest[p:]
    return pos_count


GAMES = ['互動遊戲_5章末_方程總複習大挑戰_投影版.html']


def inject():
    keep = ('id', 'num', 't', 'core', 'ask', 'q', 'a', 'opts', 'why', 'long')
    data = [{k: v for k, v in L.items() if k != 'qs'} | {'qs': [{k: Q[k] for k in keep if k in Q} for Q in L['qs']]}
            for L in LEVELS]
    js = json.dumps(data, ensure_ascii=False, indent=1)
    for f in GAMES:
        p = HERE / f
        t = p.read_text(encoding='utf-8')
        t2, k = re.subn(r'/\*BANK\*/.*?/\*END\*/', lambda _: '/*BANK*/' + js + '/*END*/', t, flags=re.S)
        assert k == 1, f
        p.write_text(t2, encoding='utf-8')
        print('注入', f)


# ---------------------------------------------------------------- 講義紀錄表（docx）
def D(t):
    def conv(mo):
        e = mo.group(1).replace('×', '*')
        e = re.sub(r'F\(([^,()]+),([^()]+)\)', r'frac(\1,\2)', e)
        return '{' + e + '}'
    t = re.sub(r'\$(.+?)\$', conv, t)
    return re.sub(r'\[\[(.+?)\]\]', r'【\1】', t)


def build_sheet():
    sys.path.insert(0, str(HERE))
    from ch5_common import (para, heading, masthead, student_info_row, grid, tight, card, shaded_box,
                            answers, notes, build_docx, W, GREY_FILL, _tbl, nm, FOOT, SUBJ)
    G = lambda s: {'p': [tight(para(nm(s), sz=22))], 'shd': GREY_FILL}

    P = [masthead(SUBJ, '第五章 一元一次方程　章末複習', '講義＋遊戲紀錄表'), student_info_row()]
    P += [shaded_box('今日玩法：先用 10 分鐘看講義，然後全班玩「方程總複習大挑戰」。第 1–2 頁是講義，玩的時候可以翻看；'
                     '紀錄表每一題都要圈答案。')]
    # ---- 講義（精簡自 講義練習_5章末_複習：刪去應用題相關的行）
    P += [heading('一、全章重溫'),
          grid([('概念', '要記住', '例'),
                ('方程', '含有未知數的等式', '{2x+1=7}'),
                ('方程的解', '使方程左、右兩邊的值相等的未知數的值', '{x=3} 是 {2x+1=7} 的解'),
                ('一元一次方程', '一個未知數、未知數的次數是 1、整式', '{frac(x,3)=4} 是；{x^2=9} 不是'),
                ('等式的性質', '兩邊加減同一個數；兩邊乘同一個數，或除以同一個不為 0 的數', '由 {x-3=8} 得 {x=11}'),
                ('移項', '把某一項變號後，移到等號另一邊', '由 {3x+2=11} 得 {3x=11-2}')],
               [2300, 4900, W - 7200], sz=22)]
    P += [heading('二、解一元一次方程五步'),
          card('解一元一次方程五步',
               [('分：去分母', None), ('括：去括號', None), ('移：移項', None),
                ('合：合併同類項', None), ('化：係數化為 1', None)],
               trigger='解任何一元一次方程的時候（沒有分母就從「括」開始，沒有括號就從「移」開始）',
               fading='講義全卡 → 遊戲每關頂部重現字卡 → 紀錄表自己圈答案', compact=True)]
    P += [heading('三、最容易錯的五個地方'),
          grid([('常見寫法', '正確寫法', '差在這裡'),
                ('由 {5x-3=2x+9} 得 {5x-2x=9-3}', G('{5x-2x=9+3}'), '※ 移過等號要變號'),
                ('由 {-frac(1,2)x=4} 得 {x=-2}', G('{x=-8}'), '※ 係數化為 1：兩邊乘 {-2}'),
                ('{-2(x-3)} 去括號得 {-2x-6}', G('{-2x+6}'), '※ 負數乘括號內每一項'),
                ('由 {frac(x,2)-1=frac(x,3)} 得 {3x-1=2x}', G('{3x-6=2x}'), '※ 沒有分母的項也要乘'),
                ('由 {frac(x,2)-frac(x-1,3)=1} 得 {3x-2x-2=6}', G('{3x-2x+2=6}'), '※ 分子是多項式要加括號')],
               [4300, 2700, W - 7000], sz=22)]

    # ---- 紀錄表
    P += [heading('四、遊戲紀錄表', page_break_before=True),
          tight(para('先圈答案；揭曉後答對打 ✔，答錯在「改正」欄寫正確答案。5 分鐘版只做 ★ 題。', sz=22),
                line=300, after=20),
          tight(para(f'我的成績：答對 ＿＿＿ ／ {sum(len(L["qs"]) for L in LEVELS)} 題'
                     f'（5 分鐘版：答對 ＿＿＿ ／ {sum(1 for L in LEVELS for Q in L["qs"] if Q.get("core"))} 題）',
                     bold=True, sz=22), line=300, after=60)]
    w = [700, 6950, 1800, 480]
    w.append(W - sum(w))
    vis = lambda o: sum(2 if '一' <= c <= '鿿' else 1 for c in re.sub(r'[$]|F\(|[(),]', '', o))
    for li, L in enumerate(LEVELS):
        rows = [{'hdr': True, 'cells': [{'p': [tight(para(f'第 {li + 1} 關　{L["key"]}　（{" → ".join(L["steps"])}）',
                                                         bold=True, sz=23))], 'shd': GREY_FILL, 'span': 5}]},
                {'hdr': True, 'cells': [{'p': [tight(para(h, bold=True, sz=21, jc='center'))], 'shd': GREY_FILL}
                                        for h in ('題號', '題目', '圈答案', '✔', '改正')]}]
        for Q in L['qs']:
            parts = Q['q'].split('<br>')
            head = (D(Q['ask']) + '　') if Q.get('ask') else ''
            qp = [tight(para(nm(head + D(parts[0])), sz=22), line=270, after=10)]
            if Q.get('opts') == LINES:
                cells = [f'{CIRC[i]} {D(re.sub(r"^第 \d 行　", "", p_))}' for i, p_ in enumerate(parts[1:])]
                cells.append(f'{CIRC[3]} 沒有錯')
                qp += [tight(para(nm('　　'.join(cells[:2])), sz=22), line=270, after=0),
                       tight(para(nm('　　'.join(cells[2:])), sz=22), line=270, after=0)]
                mine = ' '.join(CIRC)
            elif Q['t'] == 'mc':
                ops = [f'{CIRC[i]} {D(o)}' for i, o in enumerate(Q['opts'])]
                tot = sum(vis(o) for o in Q['opts'])
                if tot <= 18 and vis(Q.get('ask', '') + parts[0]) + tot <= 34:
                    qp[0] = tight(para(nm(head + D(parts[0]) + '　　' + '　'.join(ops)), sz=22), line=270, after=10)
                    lines = []
                elif tot <= 26:
                    lines = ['　　'.join(ops)]
                else:
                    lines = ['　　'.join(ops[:2]), '　　'.join(ops[2:])]
                qp += [tight(para(nm(ln), sz=22), line=270, after=0) for ln in lines]
                mine = ' '.join(CIRC[:len(Q['opts'])])
            else:
                mine = '　'.join(Q['opts'])
            star = '★' if Q.get('core') else ''
            rows.append({'cells': [
                [tight(para(f'{Q["num"]}{star}', bold=True, sz=22, jc='center'))],
                qp,
                [tight(para(mine, sz=24, jc='center', bold=True))],
                [tight(para('', sz=22))],
                [tight(para('', sz=22))]], 'h': 0})
        P += [_tbl(rows, w, trailing_blank=False)] + ([tight(para('', sz=10), line=160, after=0)] if li < len(LEVELS) - 1 else [])
    # ---- 教師頁
    ans = []
    for li, L in enumerate(LEVELS):
        parts = []
        for Q in L['qs']:
            if Q['t'] == 'mc':
                parts.append(f'{Q["num"]}．{CIRC[Q["opts"].index(Q["a"])]} {D(Q["a"])}')
            else:
                parts.append(f'{Q["num"]}．{Q["a"]}')
        ans.append(f'第 {li + 1} 關（{L["key"]}）：' + '　'.join(parts))
    ans += ['投影版按 Space 揭曉／下一題，數字鍵 1–4 為該隊加 10 分，Shift＋數字扣 10 分，← 回上一題。',
            '題目來源：講義練習_5章末_複習 改寫——保留第 1、2、3、5、6 題與錯誤對比表；刪去文字應用題'
            '（原第 4、7、8、10 題）及新定義題（原第 9 題）；另加簡單題（第 1、3、4、6、7、8、15 題）及兩題找錯題（第 20、21 題）；'
            '逐題 sympy 驗算見 驗算_第五章_一元一次方程.md 文末。']
    P += answers(ans)
    P += notes('D14 錯誤分析對比', ('D2 手順卡',),
               '學生不喜歡做紙本練習（5.1-1 起改用遊戲）。章末複習沿用講義已定的設計：'
               '講義保留全章重溫、五步手順卡與錯誤對比表；練習改寫成選擇／是非題，按「認識方程 → 解簡單方程 → '
               '去分母與找錯」三關闖關。依使用者要求刪去全部文字應用題，並加入一步就解得出的簡單題，'
               '讓程度較弱的學生在每關開頭都答得到。',
               '正誤對比：講義五列雙欄 → 遊戲第 10、12、16、17 題把常見錯法放進干擾選項、第 19 題逐行找出「分子漏括號」'
               ' → 第 20 題「沒有錯」、第 21 題錯在「化」，防止學生見題就說錯、只盯住移項。'
               '手順卡：講義全卡 → 遊戲每關頂部重現四步字卡 → 答錯時解說用同一組字卡。',
               'A—2—3　掌握一元一次方程的一般解法，能解數字係數的一元一次方程',
               '課本 p.111–141 全章（PDF 第 118–148 頁）',
               '只出投影版：學生舉手指作答、紀錄表圈號碼，分隊加分。5 分鐘版 14 題（★），完整版 22 題。')
    out = HERE / '講義紀錄表_5章末_複習_遊戲版.docx'
    print(build_docx(P, str(out), footer_text=FOOT))


if __name__ == '__main__':
    pos = finalize()
    rows, bad = verify()
    print('| # | id | 5 分鐘版 | 題目 | 答案 | 驗算 | 結果 |\n|---|---|---|---|---|---|---|')
    for r in rows:
        print('| ' + ' | '.join(str(c) for c in r) + ' |')
    n = len(rows)
    print(f'\n共 {n} 題；5 分鐘版 {sum(1 for r in rows if r[2])} 題；四選一答案位置分佈 ①②③④＝{pos}；FAIL：{bad or "無"}')
    if bad:
        sys.exit(1)
    if '--inject' in sys.argv:
        inject()
        build_sheet()
