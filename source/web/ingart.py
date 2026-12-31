import os
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
"""Painted ingredient drawings, composed per recipe into one picture (an SVG data URL made in the app)."""
import json
g = {}
g['__file__'] = HERE + 'build.py'; exec(open(HERE + 'build.py').read(), g)
paint, FILTERS, KINDS_RAW = g['paint'], g['FILTERS'], None
I = 'stroke="#4A3523" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"'
T = 'stroke="#4A3523" stroke-width="1" stroke-linejoin="round" stroke-linecap="round"'

A = {}
A['egg'] = f'<path d="M50 16 C67 16 77 44 77 61 C77 79 65 89 50 89 C35 89 23 79 23 61 C23 44 33 16 50 16Z" fill="#F3E6CF" {I}></path><path d="M40 34 C44 27 50 25 53 27" fill="none" stroke="#FFFBF2" stroke-width="5" stroke-linecap="round"></path><path d="M30 70 C36 82 56 86 66 76" fill="none" stroke="#D9C4A0" stroke-width="3" opacity="0.8"></path>'
A['flour'] = f'<path d="M30 34 L26 82 Q26 90 34 90 L66 90 Q74 90 74 82 L70 34 Z" fill="#EFE3C8" {I}></path><path d="M30 34 Q36 26 42 32 Q50 22 58 32 Q64 26 70 34 Z" fill="#FBF6EA" {I}></path><rect x="28" y="36" width="44" height="6" fill="#B88A55" {T}></rect><path d="M50 52 V78 M50 58 l-6 -4 M50 58 l6 -4 M50 65 l-6 -4 M50 65 l6 -4 M50 72 l-6 -4 M50 72 l6 -4" fill="none" stroke="#B8935A" stroke-width="1.6" stroke-linecap="round"></path>'
A['butter'] = f'<path d="M16 66 L50 78 L86 62 L52 52 Z" fill="#F4EEE0" {T}></path><path d="M24 50 L56 40 L78 50 L46 61 Z" fill="#F7E39A" {I}></path><path d="M24 50 L46 61 L46 74 L24 63 Z" fill="#EDCF6B" {I}></path><path d="M46 61 L78 50 L78 63 L46 74 Z" fill="#E2BF5A" {I}></path>'
A['milk'] = f'<path d="M40 14 H60 V26 Q72 34 72 46 V84 Q72 90 66 90 H34 Q28 90 28 84 V46 Q28 34 40 26 Z" fill="#FBF8F0" {I}></path><rect x="38" y="9" width="24" height="9" rx="2" fill="#8E2F23" {T}></rect><path d="M28 54 H72 V72 H28 Z" fill="#9DB8C6" {T}></path><path d="M38 63 q6 -6 12 0 q6 6 12 0" fill="none" stroke="#FBF8F0" stroke-width="2"></path>'
A['sugar'] = f'<path d="M26 44 L50 34 L74 44 L74 74 L50 86 L26 74 Z" fill="#FFFDF8" {I}></path><path d="M26 44 L50 54 L74 44 M50 54 V86" fill="none" {T}></path><path d="M14 74 L30 67 L46 74 L46 90 L30 96 L14 90 Z" fill="#FBF6EC" {T}></path><path d="M14 74 L30 81 L46 74 M30 81 V96" fill="none" {T}></path><circle cx="62" cy="62" r="1.2" fill="#D8CDB8"></circle><circle cx="38" cy="66" r="1.2" fill="#D8CDB8"></circle>'
A['tomato'] = f'<circle cx="50" cy="58" r="30" fill="#D9503A" {I}></circle><path d="M36 44 q-6 10 -2 20" fill="none" stroke="#F09A7E" stroke-width="5" stroke-linecap="round"></path><path d="M50 30 l-10 -4 l8 6 l-12 2 l12 2 l-6 8 l8 -6 l2 8 l2 -8 l8 6 l-6 -8 l12 -2 l-12 -2 l8 -6 l-10 4 l0 -8 z" fill="#5E7F31" {T}></path>'
A['onion'] = f'<path d="M50 20 C52 30 78 40 78 62 C78 80 64 90 50 90 C36 90 22 80 22 62 C22 40 48 30 50 20 Z" fill="#D69A63" {I}></path><path d="M50 26 C46 44 38 62 40 88 M50 26 C54 44 62 62 60 88 M50 26 V90" fill="none" stroke="#A86A3A" stroke-width="1.3"></path><path d="M50 20 l-3 -10 M50 20 l4 -10" stroke="#6E8A3E" stroke-width="2.5" stroke-linecap="round"></path><path d="M40 92 q10 -4 20 0" fill="none" stroke="#8A6A45" stroke-width="1.5"></path>'
A['garlic'] = f'<path d="M50 22 C54 32 80 44 78 66 C76 84 62 90 50 90 C38 90 24 84 22 66 C20 44 46 32 50 22 Z" fill="#F2EADF" {I}></path><path d="M50 30 C44 48 40 66 44 88 M50 30 C56 48 60 66 56 88 M34 46 C30 62 32 78 38 86 M66 46 C70 62 68 78 62 86" fill="none" stroke="#C7B7A6" stroke-width="1.3"></path><path d="M44 30 q6 4 12 0" fill="none" stroke="#B49AC4" stroke-width="3" opacity="0.6"></path><path d="M50 22 l0 -10" stroke="#9C8E78" stroke-width="2.5" stroke-linecap="round"></path>'
A['chicken'] = f'<path d="M30 30 C46 14 74 22 76 44 C78 62 62 70 50 66 L36 80 Q34 88 26 86 Q20 92 16 86 Q10 82 16 76 Q12 70 20 70 L32 58 C24 50 22 38 30 30 Z" fill="#C98A4E" {I}></path><path d="M40 34 C48 28 60 30 66 38" fill="none" stroke="#E2AE72" stroke-width="5" stroke-linecap="round"></path><path d="M26 86 Q20 92 16 86 Q10 82 16 76 Q12 70 20 70" fill="#F7F0E2" {T}></path>'
A['fish'] = f'<path d="M14 56 q8 -24 46 -22 q28 2 30 22 q-4 18 -32 18 q-40 0 -44 -18z" fill="#E28C6C" {I}></path>' + ''.join(f'<path d="M{x} 38 q6 14 0 30" fill="none" stroke="#F6C1A6" stroke-width="2.2"></path>' for x in (30, 44, 58, 72)) + '<path d="M18 58 q36 8 70 -2" fill="none" stroke="#B4583D" stroke-width="1.2"></path>'
A['meat'] = f'<path d="M18 46 C20 28 48 22 66 30 C84 36 88 56 76 70 C64 84 34 84 22 72 C14 64 16 54 18 46 Z" fill="#B8443A" {I}></path><path d="M22 48 C24 34 48 28 64 34 C78 40 82 54 74 64" fill="none" stroke="#F3E6D6" stroke-width="5"></path><path d="M36 50 q10 -6 20 2 q-8 10 -20 -2z" fill="#E8D8C6" opacity="0.9"></path>'
A['cheese'] = f'<path d="M14 66 L60 30 L88 52 L88 76 L14 88 Z" fill="#F2C94C" {I}></path><path d="M14 66 L88 52" fill="none" {T}></path><path d="M14 66 L60 30 L88 52 Z" fill="#F7DA74" {T}></path><circle cx="36" cy="76" r="4" fill="#D9A82E"></circle><circle cx="62" cy="72" r="5" fill="#D9A82E"></circle><circle cx="76" cy="64" r="2.5" fill="#D9A82E"></circle><circle cx="56" cy="46" r="3" fill="#E5B53D"></circle>'
A['chocolate'] = f'<path d="M22 22 L72 16 L80 84 L30 90 Z" fill="#6B3E26" {I}></path>' + ''.join(f'<path d="M{24+i*0} {0}" fill="none"></path>' for i in range(1)) + '<path d="M38 20 L46 88 M55 18 L63 86 M24 44 L75 38 M26 66 L78 60" stroke="#4A2A18" stroke-width="2"></path><path d="M30 90 L80 84 L84 96 L34 100 Z" fill="#C9CED2" stroke="#4A3523" stroke-width="1"></path><path d="M30 28 l12 -2" stroke="#8A5A3E" stroke-width="3" stroke-linecap="round"></path>'
A['lemon'] = f'<path d="M14 56 Q14 34 46 30 Q78 28 86 52 Q88 58 92 60 Q84 62 80 70 Q66 86 40 82 Q20 78 14 64 Q8 60 14 56 Z" fill="#F2D14C" {I}></path><path d="M34 42 q10 -6 22 -4" fill="none" stroke="#FBEB9C" stroke-width="5" stroke-linecap="round"></path><path d="M58 28 q10 -16 26 -12 q-6 14 -26 12z" fill="#6E8A3E" {T}></path>'
A['banana'] = f'<path d="M18 30 Q26 76 70 80 Q84 80 90 72 Q92 66 86 68 Q60 70 40 46 Q30 34 30 24 Q26 20 18 30 Z" fill="#EFD068" {I}></path><path d="M24 34 Q34 66 72 74" fill="none" stroke="#D6B04A" stroke-width="2"></path><path d="M18 30 l-4 -8 l8 -2 l4 6" fill="#7A5A2A" {T}></path>'
A['apple'] = f'<path d="M50 34 C40 24 18 26 18 52 C18 74 34 90 50 84 C66 90 82 74 82 52 C82 26 60 24 50 34 Z" fill="#C8403A" {I}></path><path d="M30 46 q2 -10 12 -12" fill="none" stroke="#E98A7A" stroke-width="5" stroke-linecap="round"></path><path d="M50 34 q2 -12 6 -18" fill="none" stroke="#6B4A2A" stroke-width="2.5" stroke-linecap="round"></path><path d="M56 22 q12 -10 22 -4 q-10 12 -22 4z" fill="#6E8A3E" {T}></path>'
A['potato'] = f'<path d="M16 54 C14 34 40 26 60 30 C82 34 90 50 84 66 C78 82 50 86 32 80 C20 76 16 66 16 54 Z" fill="#C9A06A" {I}></path><circle cx="36" cy="48" r="1.8" fill="#8A6236"></circle><circle cx="62" cy="44" r="1.8" fill="#8A6236"></circle><circle cx="52" cy="66" r="1.8" fill="#8A6236"></circle><circle cx="72" cy="62" r="1.5" fill="#8A6236"></circle><path d="M30 40 q10 -6 22 -6" fill="none" stroke="#E2C48E" stroke-width="4" stroke-linecap="round"></path>'
A['carrot'] = f'<path d="M30 30 C40 24 50 28 54 36 L82 86 Q84 90 80 88 L32 52 C24 46 24 36 30 30 Z" fill="#E8843A" {I}></path><path d="M44 46 l6 -3 M54 58 l6 -3 M62 70 l6 -3 M38 40 l4 -2" stroke="#B85E22" stroke-width="1.5" stroke-linecap="round"></path><path d="M32 32 Q20 14 28 8 M34 30 Q32 10 42 8 M30 34 Q10 24 12 16" fill="none" stroke="#5E7F31" stroke-width="3" stroke-linecap="round"></path>'
A['pepper'] = f'<path d="M30 34 C20 40 18 66 26 80 C32 90 42 88 50 84 C58 88 68 90 74 80 C82 66 80 40 70 34 C62 30 56 34 50 34 C44 34 38 30 30 34 Z" fill="#C93A2E" {I}></path><path d="M50 36 V82" fill="none" stroke="#9E2A20" stroke-width="1.4"></path><path d="M34 44 q-4 14 0 26" fill="none" stroke="#E87A6A" stroke-width="4" stroke-linecap="round"></path><path d="M50 34 q0 -10 8 -16 q4 2 2 4 q-6 4 -6 12" fill="#5E7F31" {T}></path>'
A['herbs'] = f'<path d="M50 92 Q48 60 52 20" fill="none" stroke="#4F6E2C" stroke-width="2.2" stroke-linecap="round"></path>' + ''.join(f'<path d="M{50 + (1 if s > 0 else -1)} {y} q{s*14} -6 {s*20} -18 q{-s*16} 2 {-s*20} 18z" fill="#6E9A3E" {T}></path>' for y, s in ((80, 1), (70, -1), (60, 1), (50, -1), (40, 1), (30, -1))) + f'<path d="M52 22 q-6 -10 0 -16 q6 6 0 16z" fill="#7FAA48" {T}></path>'
A['pasta'] = f'<path d="M22 30 L80 22 L84 34 L26 42 Z" fill="#E9C66C" {I}></path><path d="M18 50 L76 44 L80 56 L22 62 Z" fill="#EBCB78" {I}></path><path d="M24 70 L82 64 L86 76 L28 82 Z" fill="#E6C062" {I}></path><path d="M36 30 l2 10 M50 28 l2 10 M64 26 l2 10 M34 50 l2 10 M48 48 l2 10 M62 47 l2 10 M40 70 l2 10 M54 68 l2 10 M68 66 l2 10" stroke="#C9A04A" stroke-width="1.3"></path>'
A['rice'] = f'<path d="M14 54 Q16 90 50 90 Q84 90 86 54 Z" fill="#8FAFC2" {I}></path><path d="M14 54 Q20 32 50 30 Q80 32 86 54 Z" fill="#FBF8F0" {I}></path>' + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="2.4" ry="1.2" fill="#E8E0D0" transform="rotate({r} {x} {y})"></ellipse>' for x, y, r in ((36, 44, 20), (48, 38, -30), (60, 44, 40), (44, 50, 0), (66, 50, -20), (54, 46, 60), (30, 52, 10))) + '<path d="M24 66 q26 14 52 0" fill="none" stroke="#FBF8F0" stroke-width="2" opacity="0.7"></path>'
A['bread'] = f'<path d="M12 70 C10 40 30 28 50 28 C70 28 90 40 88 70 Z" fill="#B57434" {I}></path><path d="M12 70 H88 V80 Q88 86 82 86 H18 Q12 86 12 80 Z" fill="#9A5E28" {I}></path><path d="M30 44 l10 10 M46 38 l10 12 M62 40 l10 12" stroke="#E8B870" stroke-width="3" stroke-linecap="round"></path>'
A['berry'] = f'<path d="M50 30 C70 28 82 40 78 56 C74 72 60 88 50 90 C40 88 26 72 22 56 C18 40 30 28 50 30 Z" fill="#D2373A" {I}></path>' + ''.join(f'<path d="M{x} {y} l1 2" stroke="#F6D77A" stroke-width="1.8" stroke-linecap="round"></path>' for x, y in ((36, 46), (50, 44), (64, 46), (42, 58), (58, 58), (34, 64), (66, 64), (48, 70), (56, 76), (44, 80))) + f'<path d="M50 32 l-12 -6 l8 -2 l-6 -8 l10 6 l0 -10 l4 10 l10 -6 l-6 8 l8 2 l-12 6z" fill="#5E7F31" {T}></path>'
A['mushroom'] = f'<path d="M12 50 C12 26 34 16 50 16 C66 16 88 26 88 50 Q88 56 80 56 H20 Q12 56 12 50 Z" fill="#9C6B44" {I}></path><path d="M38 56 Q34 80 36 88 Q50 92 64 88 Q66 80 62 56 Z" fill="#F1E8D8" {I}></path><circle cx="34" cy="36" r="3.5" fill="#C49A70"></circle><circle cx="60" cy="28" r="4" fill="#C49A70"></circle><circle cx="70" cy="42" r="3" fill="#C49A70"></circle>'
A['oil'] = f'<path d="M44 10 H56 V26 Q70 34 70 50 V84 Q70 92 62 92 H38 Q30 92 30 84 V50 Q30 34 44 26 Z" fill="#D9C46A" opacity="0.95" {I}></path><rect x="42" y="6" width="16" height="8" rx="2" fill="#4F6136" {T}></rect><path d="M30 60 H70 V78 H30 Z" fill="#F4EEE0" {T}></path><path d="M44 68 q6 -6 12 0 q-6 6 -12 0z" fill="#6E8A3E"></path>'
A['honey'] = f'<path d="M26 34 H74 V82 Q74 90 66 90 H34 Q26 90 26 82 Z" fill="#E3A632" {I}></path><rect x="24" y="24" width="52" height="12" rx="3" fill="#B88A55" {I}></rect><path d="M26 46 q12 8 24 0 q12 -8 24 0" fill="none" stroke="#F5CB6A" stroke-width="3"></path><path d="M64 26 L84 6" stroke="#A9763F" stroke-width="4" stroke-linecap="round"></path>'
A['cream'] = f'<path d="M28 34 H72 L68 86 Q68 90 62 90 H38 Q32 90 32 86 Z" fill="#FBF8F0" {I}></path><path d="M26 30 H74 V38 H26 Z" fill="#9DB8C6" {I}></path><path d="M32 54 H69 V70 H33 Z" fill="#E7D6B8" {T}></path><path d="M40 62 q10 -6 20 0" fill="none" stroke="#8E2F23" stroke-width="2"></path>'
A['nuts'] = f'<path d="M30 30 C46 18 72 28 70 50 C68 70 44 82 30 70 C18 60 18 40 30 30 Z" fill="#B07A44" {I}></path><path d="M30 34 C40 46 40 60 32 68 M44 26 C52 40 54 58 48 74 M58 30 C64 42 64 58 58 70" fill="none" stroke="#7E5228" stroke-width="1.5"></path><path d="M60 64 C70 56 88 62 86 76 C84 88 68 92 60 84 C54 78 54 70 60 64 Z" fill="#C89262" {I}></path>'
A['cucumber'] = f'<path d="M14 64 C14 50 30 40 56 32 C76 26 90 30 88 40 C86 50 72 58 48 68 C28 76 14 76 14 64 Z" fill="#5E8A3E" {I}></path><path d="M22 60 C40 50 60 42 80 36" fill="none" stroke="#8FB86A" stroke-width="3" stroke-linecap="round"></path><circle cx="68" cy="74" r="14" fill="#CFE3A8" {I}></circle><circle cx="68" cy="74" r="9" fill="#E8F1CF"></circle>'
A['avocado'] = f'<path d="M50 14 C64 14 70 34 76 52 C82 74 68 90 50 90 C32 90 18 74 24 52 C30 34 36 14 50 14 Z" fill="#4F6E2C" {I}></path><path d="M50 22 C60 22 64 38 68 54 C72 72 62 82 50 82 C38 82 28 72 32 54 C36 38 40 22 50 22 Z" fill="#CFE08A"></path><circle cx="50" cy="62" r="11" fill="#8A5A2E" {T}></circle>'
A['shrimp'] = f'<path d="M66 24 C86 32 88 64 66 76 C50 84 30 80 22 70 Q30 64 40 66 C52 68 62 60 62 48 C62 38 56 32 48 30 Q54 20 66 24 Z" fill="#EE8E64" {I}></path><path d="M60 28 q8 8 6 18 M64 50 q8 6 6 16 M52 64 q4 8 -2 14" fill="none" stroke="#C9643E" stroke-width="1.5"></path><path d="M22 70 l-10 -6 l4 10 z" fill="#EE8E64" {T}></path>'

import random as _r
_r.seed(7)
def _dots(n, x0, x1, y0, y1, cols, rx=2.2, ry=1.4):
    out = ''
    for _ in range(n):
        x, y = _r.uniform(x0, x1), _r.uniform(y0, y1)
        out += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx}" ry="{ry}" fill="{_r.choice(cols)}" transform="rotate({_r.randint(0,180)} {x:.1f} {y:.1f})"></ellipse>'
    return out
A['grains'] = (f'<path d="M12 56 Q14 90 50 90 Q86 90 88 56 Z" fill="#A9733F" {I}></path><path d="M20 66 Q50 74 80 66" fill="none" stroke="#C99560" stroke-width="2"></path>'
    f'<path d="M12 56 Q18 34 50 32 Q82 34 88 56 Z" fill="#E6CB8E" {I}></path>' + _dots(46, 22, 78, 38, 54, ['#C9A060', '#F3E2B4', '#B88A4A', '#E0BE7A'], 1.8, 1.1) +
    f'<path d="M66 40 L92 14" stroke="#8A5E32" stroke-width="5" stroke-linecap="round"></path><ellipse cx="64" cy="42" rx="9" ry="6" fill="#B88555" {T}></ellipse>')
A['seeds'] = (f'<ellipse cx="50" cy="66" rx="38" ry="18" fill="#EDE3CF" {I}></ellipse><ellipse cx="50" cy="63" rx="28" ry="11" fill="#F7F0E2"></ellipse>' +
    _dots(40, 28, 72, 56, 68, ['#3E3A34', '#6B6258', '#D9CBA8', '#8C7B62'], 1.9, 1.1))
A['legumes'] = (f'<path d="M14 54 Q16 90 50 90 Q84 90 86 54 Z" fill="#C6D3CF" {I}></path><path d="M14 54 Q22 34 50 32 Q78 34 86 54 Z" fill="#C97F45" {I}></path>' +
    ''.join(f'<ellipse cx="{x}" cy="{y}" rx="4.2" ry="3" fill="{c}" {T}></ellipse>' for x, y, c in ((30, 48, '#D9915A'), (40, 42, '#E8A266'), (52, 40, '#C8763E'), (64, 44, '#E09A5E'), (72, 50, '#D28650'), (46, 50, '#EBAC70'), (58, 50, '#C9803F'), (36, 54, '#E39C62'), (66, 54, '#D88E55'))))
A['greens'] = ''.join(f'<path d="M50 88 C{cx-22} {cy+10} {cx-24} {cy-26} {cx} {cy-34} C{cx+24} {cy-26} {cx+22} {cy+10} 50 88 Z" fill="{c}" {I}></path><path d="M50 88 Q{cx} {cy} {cx} {cy-30}" fill="none" stroke="#C9DDA0" stroke-width="1.6"></path>' for cx, cy, c in ((32, 52, '#5F8B3A'), (68, 52, '#6E9A44'), (50, 44, '#4F7A30')))
A['eggplant'] = f'<path d="M62 30 C80 36 86 60 72 78 C60 92 34 92 24 80 C14 68 22 54 36 50 C48 46 50 32 62 30 Z" fill="#5B2E5E" {I}></path><path d="M32 66 q10 -10 22 -10" fill="none" stroke="#8D5C8E" stroke-width="4" stroke-linecap="round"></path><path d="M58 32 q8 -6 16 2 q-4 6 -10 4 z" fill="#5E7F31" {T}></path><path d="M66 30 q4 -10 2 -18" stroke="#5E7F31" stroke-width="3" stroke-linecap="round"></path>'
A['orange'] = f'<circle cx="50" cy="58" r="30" fill="#EE9B32" {I}></circle><path d="M36 44 q-6 8 -4 18" fill="none" stroke="#F7C27A" stroke-width="5" stroke-linecap="round"></path>' + ''.join(f'<circle cx="{x}" cy="{y}" r="0.9" fill="#C97A1E"></circle>' for x, y in ((44, 70), (60, 62), (66, 48), (52, 50), (40, 58), (58, 76), (70, 66))) + f'<path d="M50 28 q8 -14 22 -10 q-8 12 -22 10z" fill="#6E8A3E" {T}></path>'
A['peach'] = f'<path d="M50 30 C30 26 16 42 18 60 C20 80 36 90 50 88 C64 90 80 80 82 60 C84 42 70 26 50 30 Z" fill="#F2A06A" {I}></path><path d="M50 30 C44 48 44 70 50 88" fill="none" stroke="#D9774A" stroke-width="1.6"></path><path d="M62 44 q8 8 6 22" fill="none" stroke="#F8C79A" stroke-width="5" stroke-linecap="round"></path><path d="M50 30 q10 -14 24 -10 q-8 12 -24 10z" fill="#6E8A3E" {T}></path>'
A['coconut'] = f'<path d="M14 54 Q14 86 50 86 Q86 86 86 54 Z" fill="#7A5232" {I}></path><path d="M20 54 Q22 80 50 80 Q78 80 80 54 Z" fill="#FBF7EE"></path><ellipse cx="50" cy="54" rx="36" ry="8" fill="#F4EEE2" {I}></ellipse>'
A['cinnamon'] = ''.join(f'<g transform="rotate({a} 50 56)"><rect x="22" y="{y}" width="56" height="12" rx="6" fill="#9A5A2C" {I}></rect><path d="M24 {y+6} H76" stroke="#C88A55" stroke-width="2"></path><ellipse cx="22" cy="{y+6}" rx="4" ry="6" fill="#B87440" {T}></ellipse></g>' for a, y in ((-18, 40), (-8, 56))) + f'<path d="M66 72 l4 -10 l4 10 l10 2 l-8 6 l2 10 l-8 -6 l-8 6 l2 -10 l-8 -6z" fill="#8A4A24" {T}></path>'
A['corn'] = f'<path d="M50 14 C64 16 70 40 68 62 C66 80 58 90 50 90 C42 90 34 80 32 62 C30 40 36 16 50 14 Z" fill="#F2CF4E" {I}></path>' + ''.join(f'<circle cx="{x}" cy="{y}" r="2.6" fill="#E3B536"></circle>' for y in range(26, 84, 7) for x in (42, 50, 58)) + f'<path d="M50 90 C30 86 20 60 24 40 C30 60 40 74 50 90 Z" fill="#7FA04A" {I}></path><path d="M50 90 C70 86 80 60 76 40 C70 60 60 74 50 90 Z" fill="#6E8A3E" {I}></path>'
A['peas'] = f'<path d="M12 60 C24 36 70 30 90 44 C80 66 36 76 12 60 Z" fill="#7FAA48" {I}></path>' + ''.join(f'<circle cx="{x}" cy="{y}" r="6.5" fill="#9BCB5E" {T}></circle>' for x, y in ((30, 54), (44, 50), (58, 47), (72, 46))) + '<path d="M12 60 C30 64 60 60 90 44" fill="none" stroke="#5E7F31" stroke-width="1.6"></path>'
A['yogurt'] = f'<path d="M24 36 H76 L70 84 Q70 90 62 90 H38 Q30 90 30 84 Z" fill="#FBF8F2" {I}></path><path d="M22 30 H78 V38 H22 Z" fill="#C9D9E2" {I}></path><path d="M30 46 Q50 38 70 46" fill="none" stroke="#EDE6DA" stroke-width="3"></path><path d="M40 60 q10 6 20 0" fill="none" stroke="#9DB8C6" stroke-width="2"></path>'
A['redberries'] = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {T}></circle><circle cx="{x-r*0.35:.1f}" cy="{y-r*0.35:.1f}" r="{r*0.28:.1f}" fill="#F4A39A" opacity="0.8"></circle>' for x, y, r, c in ((34, 64, 11, '#B82E3A'), (56, 70, 12, '#C93A3F'), (46, 48, 10, '#A82634'), (68, 52, 10, '#BF3340'), (28, 46, 8, '#C4404A'))) + f'<path d="M46 38 q4 -14 14 -20" fill="none" stroke="#5E7F31" stroke-width="2" stroke-linecap="round"></path>'
A['blueberries'] = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {T}></circle><path d="M{x-2} {y-r+3} l2 2 l2 -2" fill="none" stroke="#2C2F55" stroke-width="1.2"></path><circle cx="{x-r*0.4:.1f}" cy="{y-r*0.1:.1f}" r="{r*0.25:.1f}" fill="#8C9CC8" opacity="0.7"></circle>' for x, y, r, c in ((34, 64, 11, '#3F4A86'), (56, 70, 12, '#4A5694'), (46, 48, 10, '#36407A'), (68, 52, 10, '#45508C'), (28, 46, 8, '#505C9A'))) + f'<path d="M70 40 q10 -10 18 -6 q-8 10 -18 6z" fill="#6E8A3E" {T}></path>'
# an empty bowl with steam: used only when none of the recipe's ingredients has a drawing
A['plainbowl'] = f'<path d="M10 52 Q12 90 50 90 Q88 90 90 52 Z" fill="#E9DCC0" {I}></path><ellipse cx="50" cy="52" rx="40" ry="9" fill="#F7EEDC" {I}></ellipse><path d="M22 64 Q50 74 78 64" fill="none" stroke="#B89B6E" stroke-width="2"></path><path d="M38 40 q-6 -8 0 -16 q6 -8 0 -16 M52 38 q-6 -8 0 -16 q6 -8 0 -16 M66 40 q-6 -8 0 -16 q6 -8 0 -16" fill="none" stroke="#B9A27E" stroke-width="2.2" stroke-linecap="round" opacity="0.7"></path>'

# what each drawing stands for, in the order recipes should prefer them (main ingredients first)
MATCH = [
    ('chicken', r'\bchicken|пилешк|\bturkey|мисирк'), ('fish', r'salmon|\bfish(?! sauce)|\btuna|\bcod\b|trout|sea ?bass|риба|лосос|туна'), ('shrimp', r'shrimp|prawn|скампи'),
    ('meat', r'\bbeef|steak|\bpork|\blamb\b|\bmince|ground (?:beef|meat|pork)|bacon|\bham\b|sausage|месо|свинск|телешк|кебапч|сланин'),
    ('pasta', r'pasta|spaghetti|penne|fettuccine|tagliatelle|linguine|noodle|macaroni|lasagn|макарон|шпагети'), ('rice', r'\brice\b(?! (?:vinegar|flour|paper|cakes?))|ориз|risotto|arborio'),
    ('grains', r'amaranth|quinoa|\boats?\b|oatmeal|buckwheat|millet|bulgur|couscous|semolina|polenta|cornmeal|barley|spelt|farro|granola|muesli|овес|овесн|хељда|просо|булгур|гриз|амарант|киноа|палент'),
    ('legumes', r'lentil|chickpea|garbanzo|\bbeans?\b(?! sprouts)|edamame|леќа|наут|грав'),
    ('mushroom', r'mushroom|печурк'), ('tomato', r'tomato|домат|passata'), ('pepper', r'\b(?:bell|red|green|yellow|orange|sweet) peppers?\b(?! flakes)|capsicum|пиперк'),
    ('eggplant', r'eggplant|aubergine|патлиџан'), ('avocado', r'avocado'), ('cucumber', r'cucumber|zucchini|courgette|краставиц|тиквичк'), ('potato', r'potato|компир'),
    ('carrot', r'carrot|морков'), ('corn', r'\bcorn\b(?! ?(?:starch|flour|meal|syrup|flakes))|sweetcorn|пченка'), ('peas', r'\bpeas\b|грашок'),
    ('greens', r'spinach|\bkale\b|lettuce|cabbage|\bchard\b|rocket|arugula|спанаќ|зелка|марула|блитва'),
    ('berry', r'strawberr|јагод'), ('blueberries', r'blueberr|bilberr|blackberr|боровинк|капин'), ('redberries', r'raspberr|cranberr|goji|cherr|redcurrant|currant|малин|цреш|вишн|брусниц|\bberries\b|бобинк'), ('banana', r'banana|банан'),
    ('apple', r'\bapples?\b(?! (?:cider|vinegar|juice))|јаболк'), ('peach', r'peach|apricot|nectarine|праск|кајсиј'), ('orange', r'\boranges?\b(?! (?:juice|zest|blossom))|mandarin|clementine|tangerine|портокал|мандарин'),
    ('lemon', r'\blemons?\b|\blimes?\b|лимон'), ('coconut', r'coconut|кокос'), ('chocolate', r'chocolate|cocoa|чоколад|какао'),
    ('cheese', r'cheese|parmesan|parmigiano|feta|mozzarella|cheddar|ricotta|mascarpone|halloumi|кашкавал|сирење|урда'),
    ('nuts', r'walnut|almond|pecan|hazelnut|peanut|cashew|pistachio|\bnuts\b|ореви|бадем|лешни|кикирики'),
    ('seeds', r'chia|flax|linseed|sesame|sunflower seeds|pumpkin seeds|\bseeds\b|семк|сусам|ленено'),
    ('honey', r'\bhoney\b|maple syrup|agave|date syrup|(?<!\p{L})мед(?!\p{L})'), ('egg', r'\beggs?\b(?!plant)|\byolks?\b|јајц'),
    ('yogurt', r'yogh?urt|kefir|skyr|јогурт|кефир'),
    ('butter', r'(?<!peanut |nut |almond |cashew |cocoa |apple |shea )\bbutter\b(?!milk)|путер'),
    ('cream', r'\bcream\b(?! of tartar| cheese)|buttermilk|sour cream|павлака'),
    ('milk', r'\bmilk\b(?! chocolate)|млеко'), ('onion', r'\bonions?\b|shallot|scallion|spring onion|кромид'), ('garlic', r'garlic|(?<!\p{L})лук(?!\p{L})'),
    ('herbs', r'parsley|\bbasil\b|cilantro|coriander leaves|\bdill\b|\bmint\b|rosemary|\bthyme\b|fresh herbs|магдонос|босилок|нане|копар'),
    ('cinnamon', r'cinnamon|vanilla|nutmeg|cardamom|star anise|цимет|ванил'),
    ('flour', r'\bflour\b|брашно'), ('sugar', r'\bsugar\b|шеќер'), ('bread', r'\bbread\b(?!crumbs)|\bbuns?\b|tortilla|\bpita\b|(?<!\p{L})леб(?!\p{L})'),
    ('oil', r'olive oil|(?<!\p{L})маслиново'),
]

def painted(svg_inner, bloom=None):
    return paint(svg_inner, bloom, 50, 55, 44, 34) if bloom else paint(svg_inner)

art = {k: paint(v) for k, v in A.items()}
dishes = {}
for k in ['pancakes', 'shakshuka', 'bowl', 'pasta', 'salmon', 'bread']:
    pass
dish = {k: paint(v) for k, v in g['KINDS_RAW'].items()}
js = 'window.RB_ART = ' + json.dumps({'filters': FILTERS, 'art': art, 'match': MATCH, 'dish': {}}) + ';\n'
js += r"""
(function () {
  var A = window.RB_ART, cache = {};
  var BLOOM = { Breakfast: '#E9B866', Lunch: '#9DB8C6', Dinner: '#D9785A', Snacks: '#C9B27A', Desserts: '#E7A486' };
  function pick(r) {
    var out = [];
    (r.ingredients || []).forEach(function (g) {
      var name = (g.key || '') + ' ' + (g.name || '');
      var processed = /\b(?:jam|jelly|preserves?|syrup|juice|extract|flavou?r(?:ing|ed)?|essence|aroma|zest|liqueur|tea|yogh?urt|compote|sauce)\b|џем|мармалад|слатко|сок|сируп|арома|есенциј/iu.test(name);
      for (var i = 0; i < A.match.length; i++) {
        var k = A.match[i][0];
        if (processed && /^(?:berry|blueberries|redberries|banana|apple|peach|orange|coconut)$/.test(k)) continue;
        if (new RegExp(A.match[i][1], 'iu').test(name)) { if (!out.some(function (o) { return o.k === k; })) out.push({ k: k, rank: i }); break; }
      }
    });
    out.sort(function (a, b) { return a.rank - b.rank; });
    return out.slice(0, 3).map(function (o) { return o.k; });
  }
  /* One picture per recipe: up to three of its ingredients, painted, on a soft wash. */
  window.RB_ingredientArt = function (r) {
    var keys = pick(r), id = r.id + ':' + keys.join(',') + ':' + r.cat;
    if (cache[id]) return cache[id];
    if (!keys.length) keys = ['plainbowl'];
    var bloom = BLOOM[r.cat] || '#D9B46A';
    var slots = keys.length === 1 ? [[60, 30, 1.0]] : keys.length === 2 ? [[22, 34, 0.86], [98, 40, 0.86]] : [[18, 26, 0.74], [104, 24, 0.74], [58, 52, 0.96]];
    var order = keys.length === 3 ? [keys[1], keys[2], keys[0]] : keys;
    var body = '<g filter="url(#rbBloom)" opacity="0.45"><ellipse cx="110" cy="96" rx="96" ry="58" fill="' + bloom + '"></ellipse><ellipse cx="160" cy="60" rx="34" ry="20" fill="' + bloom + '" opacity="0.7"></ellipse></g>';
    body += '<ellipse cx="110" cy="146" rx="90" ry="9" fill="#6B4A2A" opacity="0.14"></ellipse>';
    order.forEach(function (k, i) { var s = slots[i]; body += '<g transform="translate(' + s[0] + ' ' + s[1] + ') scale(' + s[2] + ')">' + A.art[k] + '</g>'; });
    var svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 220 160" width="440" height="320"><svg width="0" height="0">' + A.filters + '</svg>' + body + '</svg>';
    return (cache[id] = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(svg));
  };
})();
"""
open(HERE + 'ingart.js', 'w').write(js)
print(len(js), sorted(A))
