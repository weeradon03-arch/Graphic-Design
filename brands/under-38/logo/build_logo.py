"""สร้างไฟล์โลโก้ Under 38 (รอบ 10) เป็น SVG

รัน:  python3 brands/under-38/logo/build_logo.py
แก้รูปทรง/สีที่ฟังก์ชัน cat_mark() และค่าสีด้านล่าง แล้วรันใหม่
"""
import os

INK = '#161616'      # ตัวแมว / เส้น
CREAM = '#F2ECDD'    # พื้นครีม
OLIVE = '#5F6B35'    # เขียวมะกอก
EYE = '#EBC45A'      # ตาแมว
PAPER = '#FBF8F1'    # ตัวแก้ว / เส้นขาวในตัวแมว

FONTS = """<style>@import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght,SOFT@144,800,50&amp;family=DM+Serif+Display:ital@1&amp;family=Archivo:wdth,wght@125,800&amp;display=swap');
.it{font-family:'DM Serif Display',serif;font-style:italic}.rm{font-family:Fraunces,serif;font-weight:800;font-variation-settings:'SOFT' 50,'opsz' 144}.cap{font-family:Archivo,sans-serif;font-stretch:125%;font-weight:800}</style>"""


def cat_mark(ink=INK, eye=EYE, line=PAPER, cup=PAPER, sleeve=OLIVE):
    """แมวนั่งปัดแก้ว take-away ตกจากโต๊ะ · viewBox 0 0 310 222"""
    return f'''<g id="cat-mark">
<path d="M122 200 C92 200 54 202 28 205 C18 206 16 214 25 215 C62 216 100 214 126 212 Z" fill="{ink}"/>
<path d="M126 104 C104 116 94 150 96 182 C97 200 108 212 124 212 H180 C190 212 194 204 190 194 C188 176 184 152 178 130 C176 118 172 110 168 104 Z" fill="{ink}"/>
<path d="M172 122 C196 126 222 132 244 138 C255 141 253 155 242 154 C220 152 196 150 174 148 Z" fill="{ink}"/>
<path d="M112 70 C110 54 112 40 118 30 C126 36 132 42 136 46 C146 44 156 44 166 46 C170 40 176 34 184 30 C188 42 190 56 188 70 C192 86 186 100 172 106 C160 112 136 112 124 106 C112 100 108 86 112 70 Z" fill="{ink}"/>
<circle cx="136" cy="75" r="11.5" fill="{eye}"/><circle cx="166" cy="75" r="11.5" fill="{eye}"/>
<path d="M123 73 C128 66 144 64 149 70 L149 63 H123 Z M153 70 C158 64 174 66 179 73 V63 H153 Z" fill="{ink}"/>
<ellipse cx="137" cy="79" rx="4.6" ry="4.2" fill="{ink}"/><ellipse cx="167" cy="79" rx="4.6" ry="4.2" fill="{ink}"/>
<path d="M148 89 h6 l-3 3.4 Z" fill="{line}"/>
<path d="M151 93 q4 3.5 9 -0.5" fill="none" stroke="{line}" stroke-width="1.8" stroke-linecap="round"/>
<g fill="none" stroke="{line}" stroke-width="1.8" stroke-linecap="round">
<path d="M110 198 C102 178 110 160 128 163 C138 165 141 176 137 188"/>
<path d="M160 152 C162 172 164 192 166 210"/>
<path d="M236 142 l3 9 M244 141 l3 9"/>
</g>
<path d="M226 120 q8 3 10 12 M238 116 q8 3 10 12" fill="none" stroke="{ink}" stroke-width="2.4" stroke-linecap="round"/>
<g transform="rotate(38 272 152)">
<path d="M258 132 H286 L282 176 H262 Z" fill="{cup}" stroke="{ink}" stroke-width="3" stroke-linejoin="round"/>
<rect x="258.5" y="146" width="26.6" height="13" fill="{sleeve}" stroke="{ink}" stroke-width="2.4"/>
<path d="M254 124 H290 C292 124 292 132 290 132 H254 C252 132 252 124 254 124 Z" fill="{ink}"/>
<rect x="266" y="119" width="12" height="6" rx="2" fill="{ink}"/>
</g>
<path d="M300 150 C305 156 306 162 302 166 C298 162 297 156 300 150 Z" fill="{ink}"/>
<path d="M308 166 C311 170 311 174 308 176 C305 174 305 170 308 166 Z" fill="{ink}"/>
<circle cx="296" cy="180" r="2.6" fill="{ink}"/><circle cx="304" cy="188" r="1.8" fill="{ink}"/>
</g>'''


def wordmark(fill, x=0, y=0, size=72):
    cap = round(size * 0.15, 1)
    return f'''<g id="wordmark" transform="translate({x} {y})" fill="{fill}">
<text x="0" y="{size}"><tspan class="it" font-size="{size}">under</tspan><tspan class="rm" font-size="{round(size*1.08)}" dx="{round(size*0.18)}">38</tspan></text>
<text x="{round(size*0.08)}" y="{round(size*1.36)}" class="cap" font-size="{cap}" letter-spacing="{round(cap*0.18,1)}">COFFEE · ONNUT 24</text></g>'''


def svg(vb, body, bg=None):
    w, h = vb.split()[2:]
    rect = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">{FONTS}{rect}{body}</svg>\n'


def horizontal(bg, word_fill, sleeve):
    return svg('0 0 644 250', f'<g transform="translate(14 14)">{cat_mark(sleeve=sleeve)}</g>' + wordmark(word_fill, 342, 58, 72), bg)


def icon():
    head = cat_mark()
    return svg('0 0 200 200', '<defs><clipPath id="c"><circle cx="100" cy="100" r="100"/></clipPath></defs>'
               f'<circle cx="100" cy="100" r="100" fill="{OLIVE}"/>'
               f'<g clip-path="url(#c)"><g transform="translate(-125 2) scale(1.5)">{head}</g></g>')


FILES = {
    'under38-horizontal-cream.svg': horizontal(CREAM, OLIVE, OLIVE),
    'under38-horizontal-olive.svg': horizontal(OLIVE, CREAM, OLIVE),
    'under38-mark.svg': svg('10 14 308 206', cat_mark()),
    'under38-wordmark.svg': svg('0 0 300 110', wordmark(OLIVE, 6, 4, 72)),
    'under38-icon.svg': icon(),
}

if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    for name, content in FILES.items():
        with open(os.path.join(here, name), 'w') as f:
            f.write(content)
    print('\n'.join(FILES))
