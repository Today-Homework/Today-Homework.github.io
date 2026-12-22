# -*- coding: utf-8 -*-
"""새 양식 HTML 문서를 고칠 수 있는 워드 문서(.docx)로 바꾼다.

예전 양식용 변환기(_한글문서만들기.py)와 따로 둔다. 새 양식은 표 대신
'이름 - 내용' 줄(.rows/.row), '볼 수 있나' 카드(.seegrid), 화면 사진(figure.shot)
같은 새 표시를 쓰기 때문이다. 읽는 부분은 예전 것에서 그대로 가져다 쓴다.
"""
import base64, io, os, re, sys, glob, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _한글문서만들기 import (Tree, Node, find, set_font, shade, para_shade,
                            para_border, emit_inline, plain, split_block,
                            NAVY, GREY, RED, HERE)
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn

OUT = os.path.join(HERE, '한글문서')
INK  = RGBColor(0x23, 0x26, 0x2E)
BLUE = RGBColor(0x5B, 0x7C, 0xBF)
GREEN= RGBColor(0x1F, 0x7A, 0x4D)
SLATE= RGBColor(0x2B, 0x35, 0x50)

DOCS = ['한장요약.html', '동의서.html', '개인정보처리방침.html',
        '개인정보와_안전장치.html', '선생님_사용안내서.html',
        '학생_사용안내서.html', '문제해결_안내.html', '운영_안내.html']


def kid(node, tag=None, cls=None):
    for k in node.kids:
        if tag and k.tag != tag:
            continue
        if cls and cls not in k.cls():
            continue
        return k
    return None


def no_borders(table):
    """표 선을 전부 없앤다. 줄 구분은 아래쪽 옅은 선만 쓴다."""
    tbl = table._tbl
    pr = tbl.tblPr
    from docx.oxml import OxmlElement
    b = OxmlElement('w:tblBorders')
    for side in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        e = OxmlElement('w:' + side)
        e.set(qn('w:val'), 'nil')
        b.append(e)
    pr.append(b)


def cell_bottom(cell, color='EDF0F6'):
    from docx.oxml import OxmlElement
    tcPr = cell._tc.get_or_add_tcPr()
    b = OxmlElement('w:tcBorders')
    e = OxmlElement('w:bottom')
    e.set(qn('w:val'), 'single'); e.set(qn('w:sz'), '6')
    e.set(qn('w:color'), color)
    b.append(e); tcPr.append(b)


def card(cell, fill, mark, mark_color, who, what):
    shade(cell, fill)
    cell.text = ''
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(1)
    r = p.add_run(mark); set_font(r, size=8.5, bold=True, color=mark_color)
    p2 = cell.add_paragraph(); p2.paragraph_format.space_after = Pt(1)
    r = p2.add_run(who); set_font(r, size=10.5, bold=True, color=INK)
    p3 = cell.add_paragraph(); p3.paragraph_format.space_after = Pt(2)
    r = p3.add_run(what); set_font(r, size=9, color=GREY)


def put_image(cell_or_doc, src, cap, tmpdir, counter, width):
    m = re.match(r'data:image/(\w+);base64,(.*)', src or '', re.S)
    if not m:
        return
    counter[0] += 1
    path = os.path.join(tmpdir, 'pic%03d.jpg' % counter[0])
    with open(path, 'wb') as f:
        f.write(base64.b64decode(m.group(2)))
    p = cell_or_doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(2)
    p.add_run().add_picture(path, width=width)
    if cap:
        cp = cell_or_doc.add_paragraph()
        cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cp.paragraph_format.space_after = Pt(8)
        r = cp.add_run(cap); set_font(r, size=8.5, color=GREY)


def figures(node):
    """figure.shot 들을 (사진주소, 설명) 목록으로"""
    out = []
    def walk(n):
        if n.tag == 'figure' and 'shot' in n.cls():
            img = find(n, 'img')
            cap = None
            for k in n.kids:
                if 'shotcap' in k.cls():
                    cap = plain(k)
            d = find(n, 'div')
            if cap is None and d is not None and 'shotcap' in d.cls():
                cap = plain(d)
            if img is not None:
                out.append((img.attrs.get('src', ''), cap))
            return
        for k in n.kids:
            walk(k)
    walk(node)
    return out


def callout(doc, node, fill, bar):
    for i, part in enumerate(split_block(node)):
        p = doc.add_paragraph()
        para_shade(p, fill)
        para_border(p, bar, 18, ('left',))
        p.paragraph_format.left_indent = Cm(0.35)
        p.paragraph_format.space_before = Pt(8 if i == 0 else 0)
        p.paragraph_format.space_after = Pt(8)
        emit_inline(p, part, size=10)


def block(doc, node, tmpdir, counter):
    tag, c = node.tag, node.cls()
    if tag == '#text':
        return

    if tag == 'h2':
        p = doc.add_paragraph()
        r = p.add_run(plain(node))
        set_font(r, size=13.5, bold=True, color=NAVY)
        para_border(p, 'E3E8F2', 10, ('bottom',))
        p.paragraph_format.space_before = Pt(18)
        p.paragraph_format.space_after = Pt(7)

    elif tag == 'h3':
        p = doc.add_paragraph()
        r = p.add_run(plain(node))
        set_font(r, size=11.5, bold=True, color=SLATE)
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(3)

    elif tag == 'div' and 'rows' in c:
        rows = [k for k in node.kids if k.tag == 'div' and 'row' in k.cls()]
        if not rows:
            return
        t = doc.add_table(rows=0, cols=2)
        no_borders(t)
        for r_i, rw in enumerate(rows):
            cells = t.add_row().cells
            cells[0].width = Cm(4.2); cells[1].width = Cm(11.4)
            k_, v_ = kid(rw, 'div', 'k'), kid(rw, 'div', 'v')
            cells[0].text = ''
            p = cells[0].paragraphs[0]
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.space_before = Pt(4)
            if k_ is not None:
                # plain() 은 <br> 을 버려서 '학생 이름비밀번호' 처럼 붙어 나왔다.
                emit_inline(p, k_, bold=True, color=SLATE, size=10)
            cells[1].text = ''
            p = cells[1].paragraphs[0]
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.space_before = Pt(4)
            if v_ is not None:
                main = Node('div')
                small = None
                for k2 in v_.kids:
                    if k2.tag == 'small':
                        small = k2
                    else:
                        main.kids.append(k2)
                emit_inline(p, main, size=10)
                if small is not None:
                    sp = cells[1].add_paragraph()
                    sp.paragraph_format.space_after = Pt(4)
                    emit_inline(sp, small, size=9, color=GREY)
            if r_i < len(rows) - 1:
                cell_bottom(cells[0]); cell_bottom(cells[1])
        doc.add_paragraph().paragraph_format.space_after = Pt(2)

    elif tag == 'div' and 'seegrid' in c:
        cards = [k for k in node.kids if k.tag == 'div' and 'see' in k.cls()]
        if not cards:
            return
        t = doc.add_table(rows=0, cols=2)
        no_borders(t)
        for i in range(0, len(cards), 2):
            cells = t.add_row().cells
            for j, cd in enumerate(cards[i:i + 2]):
                no = 'no' in cd.cls()
                card(cells[j],
                     'FDF5F4' if no else 'F4FAF3',
                     plain(kid(cd, 'div', 'mark')) if kid(cd, 'div', 'mark') else '',
                     RED if no else GREEN,
                     plain(kid(cd, 'div', 'who')) if kid(cd, 'div', 'who') else '',
                     plain(kid(cd, 'div', 'what')) if kid(cd, 'div', 'what') else '')
        doc.add_paragraph().paragraph_format.space_after = Pt(2)

    elif tag == 'div' and 'step' in c:
        # 단계 상자 안에는 글만 있을 때도 있고 서명란·선택지가 통째로
        # 들어 있을 때도 있다. 전부 한 문단에 밀어 넣었더니 동의서 서명란이
        # '학생 이름 ___보호자 성함 ___날짜 ___' 처럼 한 줄로 붙어 나왔다.
        # 덩어리로 다뤄야 할 것은 떼어서 따로 그린다.
        num = kid(node, 'span', 'num')
        inline, chunks = Node('div'), []
        for k in node.kids:
            if k is num:
                continue
            kc = k.cls()
            if (k.tag == 'div' and ('signbox' in kc or 'pick' in kc)) or \
               (k.tag == 'p' and 'sub' in kc) or k.tag in ('ul', 'ol'):
                chunks.append(k)
            else:
                inline.kids.append(k)
        p = doc.add_paragraph()
        para_border(p, 'C9D6EE', 18, ('left',))
        p.paragraph_format.left_indent = Cm(0.4)
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(4)
        if num is not None:
            r = p.add_run('%s  ' % plain(num))
            set_font(r, size=10.5, bold=True, color=NAVY)
        emit_inline(p, inline, size=10)
        for ch in chunks:
            block(doc, ch, tmpdir, counter)

    elif tag == 'div' and ('key' in c or 'note' in c):
        callout(doc, node,
                'FFF8E8' if 'note' in c else 'F5F8FD',
                'E0A800' if 'note' in c else '5B7CBF')

    elif tag == 'div' and 'signbox' in c:
        for i, part in enumerate(split_block(node)):
            p = doc.add_paragraph()
            para_border(p, 'CFD7E6', 10, ('left',))
            p.paragraph_format.left_indent = Cm(0.4)
            p.paragraph_format.space_before = Pt(12 if i == 0 else 10)
            p.paragraph_format.space_after = Pt(10)
            emit_inline(p, part, size=11)

    elif tag == 'div' and 'pick' in c:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(0.4)
        p.paragraph_format.space_after = Pt(6)
        emit_inline(p, node, size=11)

    elif tag == 'div' and 'shots' in c:
        figs = figures(node)
        if not figs:
            return
        t = doc.add_table(rows=0, cols=2)
        no_borders(t)
        for i in range(0, len(figs), 2):
            cells = t.add_row().cells
            for j, (src, cap) in enumerate(figs[i:i + 2]):
                cells[j].text = ''
                cells[j]._tc.remove(cells[j].paragraphs[0]._p)
                put_image(cells[j], src, cap, tmpdir, counter, Cm(6.6))
        doc.add_paragraph().paragraph_format.space_after = Pt(2)

    elif tag == 'figure' and 'shot' in c:
        for src, cap in figures(node):
            put_image(doc, src, cap, tmpdir, counter, Cm(8.4))

    elif tag in ('ul', 'ol'):
        for i, li in enumerate([k for k in node.kids if k.tag == 'li'], 1):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.7)
            p.paragraph_format.space_after = Pt(2)
            r = p.add_run(('%d. ' % i) if tag == 'ol' else '· ')
            set_font(r, size=10)
            emit_inline(p, li, size=10)

    elif tag == 'p':
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(7)
        if 'sub' in c:
            emit_inline(p, node, color=GREY, size=9.5)
        else:
            emit_inline(p, node, size=10)

    elif tag == 'div':
        # 모르는 상자는 안쪽을 그대로 내려간다
        for k in node.kids:
            block(doc, k, tmpdir, counter)


def convert(src, dst, tmpdir):
    with open(src, encoding='utf-8') as f:
        html = f.read()
    html = re.sub(r'<style.*?</style>', '', html, flags=re.S)
    tr = Tree(); tr.feed(html)
    body = find(tr.root, 'body') or tr.root

    doc = Document()
    st = doc.styles['Normal']
    st.font.name = '맑은 고딕'
    st.font.size = Pt(10)
    st.element.rPr.rFonts.set(qn('w:eastAsia'), '맑은 고딕')
    for s in doc.sections:
        s.top_margin = Cm(2.0); s.bottom_margin = Cm(2.0)
        s.left_margin = Cm(2.2); s.right_margin = Cm(2.2)

    counter = [0]
    for node in body.kids:
        tag, c = node.tag, node.cls()
        if tag == '#text':
            continue
        if tag == 'p' and 'eyebrow' in c:
            p = doc.add_paragraph()
            r = p.add_run(plain(node))
            set_font(r, size=9, bold=True, color=BLUE)
            p.paragraph_format.space_after = Pt(2)
        elif tag == 'h1':
            p = doc.add_paragraph()
            r = p.add_run(plain(node))
            set_font(r, size=20, bold=True, color=NAVY)
            p.paragraph_format.space_after = Pt(3)
        elif tag == 'p' and 'lede' in c:
            p = doc.add_paragraph()
            r = p.add_run(plain(node))
            set_font(r, size=10.5, color=RGBColor(0x5E, 0x64, 0x72))
            p.paragraph_format.space_after = Pt(12)
        elif tag == 'div' and 'forwho' in c:
            p = doc.add_paragraph()
            para_shade(p, 'F5F8FD')
            para_border(p, '5B7CBF', 24, ('left',))
            p.paragraph_format.left_indent = Cm(0.35)
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(16)
            emit_inline(p, node, size=9.5)
        elif tag == 'footer':
            p = doc.add_paragraph()
            para_border(p, 'E3E8F2', 6, ('top',))
            p.paragraph_format.space_before = Pt(20)
            r = p.add_run('   '.join(plain(k) for k in node.kids if k.tag == 'span'))
            set_font(r, size=8.5, color=GREY)
        else:
            block(doc, node, tmpdir, counter)

    z = doc.settings.element.find(qn('w:zoom'))
    if z is not None and z.get(qn('w:percent')) is None:
        z.set(qn('w:percent'), '100')
    doc.save(dst)
    return os.path.getsize(dst)


def main():
    os.makedirs(OUT, exist_ok=True)
    print('새 양식 문서를 워드 문서로 바꿉니다\n')
    with tempfile.TemporaryDirectory() as tmp:
        for name in DOCS:
            s = os.path.join(HERE, name)
            if not os.path.exists(s):
                print('  · %-34s (없음, 건너뜀)' % name); continue
            dst = os.path.join(OUT, os.path.splitext(name)[0] + '.docx')
            size = convert(s, dst, tmp)
            print('  ✓ %-34s %7.0f KB' % (os.path.basename(dst), size / 1024))
    import shutil
    t = os.path.join(HERE, '보호자안내문.txt')
    if os.path.exists(t):
        shutil.copy(t, OUT); print('  ✓ %-34s (글자만)' % '보호자안내문.txt')

if __name__ == '__main__':
    main()
