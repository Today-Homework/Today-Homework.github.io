# -*- coding: utf-8 -*-
"""새 양식 HTML 문서를 한글 문서(.hwpx)로 바꾼다.

구조만 옮긴다. 색깔 상자나 카드는 한글에서 글머리 기호와 표로 바뀐다.
그림(화면 사진)은 그대로 들어간다.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _hwpx만들기 as K
from _hwpx만들기 import H, P, B, PIC, table, para, Images, build, C_BODY, C_SUB, C_HEAD
from _한글문서만들기 import Tree, Node, find, plain

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '한글문서')
K.TEMPLATE = os.path.join(HERE, '_틀.hwpx')
K.TODAY = '2026년 12월 17일'

DOCS = ['한장요약.html', '동의서.html', '개인정보처리방침.html',
        '개인정보와_안전장치.html', '선생님_사용안내서.html',
        '학생_사용안내서.html', '문제해결_안내.html', '운영_안내.html']

# figure.shot 안의 사진이 manual/ 의 어느 파일인지 알아내려고, 만들 때 쓴
# 이름을 사진 주소 대신 쓴다. HTML 에는 이름이 남아 있지 않으므로
# 문서를 만든 스크립트가 쓴 차례와 같은 차례로 목록을 둔다.
SHOTNAMES = {
 '선생님_사용안내서.html': ['T01-역할선택','T03-선생님가입','T04-홈_반없음','T05-반만들기',
   'T07-학생이름넣기','T08-발급된계정','T10-숙제내기','T11-숙제목록','T14-제출현황',
   'T15-제출물보기','T16-승인후','T12-공지쓰기','T13-선생님홈_공지','T17-선생님달력',
   'T09-학생명단','T18-선생님마이페이지'],
 '학생_사용안내서.html': ['S01-학생로그인','S02-첫로그인_비번정하기','S03-학생홈',
   'S04-숙제상세','S05-사진올리기','S06-제출완료','S09-승인받은뒤','S07-학생달력',
   'S10-지난숙제','S08-학생마이페이지'],
}


def kid(node, tag=None, cls=None):
    for k in node.kids:
        if tag and k.tag != tag:
            continue
        if cls and cls not in k.cls():
            continue
        return k
    return None


def txt(n):
    """줄바꿈을 한 칸으로, 빈칸 여러 개를 하나로.
       plain() 은 <br> 을 그냥 버려서 '학생 이름비밀번호' 처럼 붙었다.
       <br> 자리에는 가운뎃점을 넣어 두 낱말임을 보이게 한다."""
    if n is None:
        return ''
    def walk(x, out):
        if x.tag == '#text':
            out.append(x.text)
        elif x.tag == 'br':
            out.append(' · ')
        for k in x.kids:
            walk(k, out)
    out = []
    walk(n, out)
    return re.sub(r'\s+', ' ', ''.join(out)).strip()


def walk(node, out, imgs, shots, cnt):
    tag, c = node.tag, node.cls()
    if tag == '#text':
        t = txt(node)
        if t:
            out.append(P(t))
        return

    if tag == 'h2':
        out.append(H(txt(node)))
    elif tag == 'h3':
        out.append(P('◆ ' + txt(node)))
    elif tag == 'div' and 'rows' in c:
        rows = [k for k in node.kids if k.tag == 'div' and 'row' in k.cls()]
        data = []
        for rw in rows:
            k_, v_ = kid(rw, 'div', 'k'), kid(rw, 'div', 'v')
            main = Node('div'); small = None
            if v_ is not None:
                for k2 in v_.kids:
                    if k2.tag == 'small':
                        small = k2
                    else:
                        main.kids.append(k2)
            v = txt(main)
            if small is not None:
                v += '  (' + txt(small) + ')'
            data.append([txt(k_), v])
        if data:
            out.append(table(data, widths=[K.BODY_W * 28 // 100,
                                           K.BODY_W * 72 // 100], head=False))
    elif tag == 'div' and 'seegrid' in c:
        cards = [k for k in node.kids if k.tag == 'div' and 'see' in k.cls()]
        data = [[txt(kid(cd, 'div', 'mark')) + ' · ' + txt(kid(cd, 'div', 'who')),
                 txt(kid(cd, 'div', 'what'))] for cd in cards]
        if data:
            out.append(table(data, widths=[K.BODY_W * 38 // 100,
                                           K.BODY_W * 62 // 100], head=False))
    elif tag == 'div' and 'step' in c:
        # 서명란·선택지는 한 줄로 붙이면 안 된다. 떼어서 줄마다 따로 쓴다.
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
        head = txt(inline)
        out.append(P(('%s %s' % (txt(num) or '', head)).strip()))
        for ch in chunks:
            walk(ch, out, imgs, shots, cnt)
    elif tag == 'div' and ('key' in c or 'note' in c):
        out.append(P('※ ' + txt(node)))
    elif tag == 'div' and 'signbox' in c:
        for part in [k for k in node.kids if k.tag in ('div', 'p')]:
            out.append(P(txt(part)))
        out.append(P(''))
    elif tag == 'div' and 'pick' in c:
        # <br> 로 나뉜 고르는 줄들을 한 줄씩 쓴다
        line = Node('div')
        for k in node.kids:
            if k.tag == 'br':
                if txt(line): out.append(P(txt(line)))
                line = Node('div')
            else:
                line.kids.append(k)
        if txt(line): out.append(P(txt(line)))
    elif tag == 'div' and 'forwho' in c:
        out.append(P(txt(node)))
    elif tag == 'figure' and 'shot' in c:
        cap = None
        for k in node.kids:
            if 'shotcap' in k.cls():
                cap = txt(k)
        d = find(node, 'div')
        if cap is None and d is not None and 'shotcap' in d.cls():
            cap = txt(d)
        if cnt[0] < len(shots):
            out.extend(PIC(imgs, shots[cnt[0]], cap, mm=62))
            cnt[0] += 1
    elif tag in ('ul', 'ol'):
        for li in [k for k in node.kids if k.tag == 'li']:
            out.append(B(txt(li)))
    elif tag == 'p':
        t = txt(node)
        if t:
            out.append(P(t))
    elif tag in ('div', 'figure', 'section'):
        for k in node.kids:
            walk(k, out, imgs, shots, cnt)


def convert(src, dst):
    name = os.path.basename(src)
    with open(src, encoding='utf-8') as f:
        html = f.read()
    html = re.sub(r'<style.*?</style>', '', html, flags=re.S)
    tr = Tree(); tr.feed(html)
    body = find(tr.root, 'body') or tr.root

    title = txt(find(body, 'h1'))
    lede = ''
    blocks, imgs, cnt = [], Images(), [0]
    shots = SHOTNAMES.get(name, [])
    for node in body.kids:
        tag, c = node.tag, node.cls()
        if tag == '#text' or tag == 'h1':
            continue
        if tag == 'p' and 'eyebrow' in c:
            continue
        if tag == 'p' and 'lede' in c:
            lede = txt(node); continue
        if tag == 'footer':
            continue
        walk(node, blocks, imgs, shots, cnt)
    return build(dst, title, lede, blocks, imgs)


def main():
    os.makedirs(OUT, exist_ok=True)
    print('새 양식 문서를 한글 문서로 바꿉니다\n')
    for n in DOCS:
        s = os.path.join(HERE, n)
        if not os.path.exists(s):
            print('  · %-34s (없음)' % n); continue
        dst = os.path.join(OUT, os.path.splitext(n)[0] + '.hwpx')
        size = convert(s, dst)
        print('  ✓ %-34s %7.0f KB' % (os.path.basename(dst), size / 1024))

if __name__ == '__main__':
    main()
