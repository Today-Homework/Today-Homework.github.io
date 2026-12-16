# -*- coding: utf-8 -*-
"""새 문서 양식. 읽기 쉬운 쪽에 전부 걸었다.

예전 양식과 달라진 것
  · 번호를 떼고 이름으로 부른다 (04_개인정보_수집보관_명세서 → 개인정보와 안전 장치)
  · 맨 위에 '누가 · 언제 · 왜 읽나' 한 줄을 둔다
  · 글자를 키우고 줄간격을 넓혔다 (15px/1.85). 종이로 읽는 문서다
  · 표는 꼭 필요한 데만. 나머지는 읽는 흐름대로
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
TODAY = '2026년 12월 17일'

CSS = """
  @page{ margin:18mm 16mm; }
  *{ box-sizing:border-box; }
  body{
    max-width:740px; margin:0 auto; padding:40px 24px 80px;
    font-family:"Apple SD Gothic Neo","Malgun Gothic","맑은 고딕",sans-serif;
    font-size:15px; line-height:1.85; color:#23262E;
    word-break:keep-all;
  }

  /* ── 머리 ── */
  .eyebrow{ font-size:12.5px; font-weight:700; letter-spacing:.08em;
            color:#5B7CBF; margin:0 0 8px; }
  h1{ font-size:30px; font-weight:800; line-height:1.3; letter-spacing:-.02em;
      color:#15264A; margin:0 0 8px; }
  .lede{ font-size:15.5px; color:#5E6472; margin:0 0 26px; }

  /* 이 문서는 누가·언제·왜 읽나 */
  .forwho{
    border-left:4px solid #5B7CBF; background:#F5F8FD;
    padding:14px 20px; margin:0 0 36px; border-radius:0 8px 8px 0;
    font-size:14.5px; line-height:1.7;
  }
  .forwho b{ color:#15264A; }

  /* ── 구역 ── */
  h2{
    font-size:20px; font-weight:700; color:#15264A; letter-spacing:-.01em;
    margin:40px 0 14px; padding-bottom:9px; border-bottom:2px solid #E3E8F2;
  }
  h2:first-of-type{ margin-top:0; }
  h3{ font-size:16px; font-weight:700; color:#2B3550; margin:26px 0 8px; }
  p{ margin:0 0 14px; }
  .sub{ font-size:13.5px; color:#6B7280; line-height:1.7; }

  /* ── 목록: 표 대신 쓰는 기본 ── */
  .rows{ margin:0 0 18px; }
  .row{
    display:flex; gap:18px; padding:13px 0; border-bottom:1px solid #EDF0F6;
    align-items:baseline;
  }
  .row:last-child{ border-bottom:none; }
  .row .k{ flex:0 0 150px; font-weight:700; color:#2B3550; font-size:14.5px; }
  .row .v{ flex:1; min-width:0; }
  .row .v small{ display:block; color:#6B7280; font-size:13px; line-height:1.65; margin-top:2px; }
  @media(max-width:520px){
    .row{ flex-direction:column; gap:3px; }
    .row .k{ flex:none; }
  }

  ul{ margin:0 0 16px; padding-left:22px; }
  li{ margin-bottom:7px; }

  /* ── 강조 상자 ── */
  .note{
    background:#FFF8E8; border:1px solid #F0DFB4; border-radius:10px;
    padding:15px 20px; margin:0 0 20px; font-size:14.5px; line-height:1.72;
  }
  .note b{ color:#8A6400; }
  .key{
    background:#F5F8FD; border:1px solid #D9E3F3; border-radius:10px;
    padding:16px 20px; margin:0 0 20px; font-size:14.5px; line-height:1.72;
  }
  .key b{ color:#15264A; }

  /* ── 볼 수 있나 / 없나 ── */
  .seegrid{ display:grid; grid-template-columns:1fr 1fr; gap:10px; margin:0 0 18px; }
  @media(max-width:520px){ .seegrid{ grid-template-columns:1fr; } }
  .see{ border:1px solid #DCE6D8; background:#F4FAF3; border-radius:10px; padding:13px 16px; }
  .see.no{ border-color:#F0D4D2; background:#FDF5F4; }
  .see .mark{ font-size:13px; font-weight:800; letter-spacing:.04em; color:#1F7A4D; }
  .see.no .mark{ color:#C0453E; }
  .see .who{ font-weight:700; font-size:15px; margin:3px 0 1px; color:#23262E; }
  .see .what{ font-size:13.5px; color:#5E6472; }

  /* ── 서명란 ── */
  .step{ margin:0 0 22px; }
  .step .num{
    display:inline-block; background:#15264A; color:#fff; font-weight:800;
    font-size:12.5px; border-radius:20px; padding:2px 11px; margin-bottom:9px;
  }
  .pick{ font-size:16.5px; line-height:2.3; }
  .pick .box{ font-size:19px; margin-right:7px; }
  .pick .tail{ font-size:13.5px; color:#6B7280; }
  .fill{ display:inline-block; min-width:110px; border-bottom:1.3px solid #9AA0AE; }
  .signbox{ border:1.5px solid #CFD7E6; border-radius:12px; padding:22px 24px; }
  .signbox .line{ margin:0 0 17px; font-size:15.5px; }
  .signbox .line:last-child{ margin-bottom:0; }

  footer{
    margin-top:46px; padding-top:18px; border-top:1px solid #E3E8F2;
    font-size:12.5px; color:#8A8FA3; display:flex; flex-wrap:wrap; gap:6px 20px;
  }
  @media print{ body{ padding:0; max-width:none; } }
"""


def page(fname, title, eyebrow, lede, forwho, body, foot=None):
    html = """<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>%s</title>
<style>%s</style>
</head>
<body>
<p class="eyebrow">%s</p>
<h1>%s</h1>
<p class="lede">%s</p>
<div class="forwho">%s</div>
%s
<footer>%s</footer>
</body>
</html>""" % (title, CSS, eyebrow, title, lede, forwho, body,
              foot or ('<span>김주원 · kimnui2012@gmail.com</span>'
                       '<span>%s</span>' % TODAY))
    out = os.path.join(HERE, fname)
    with open(out, 'w', encoding='utf-8') as f:
        f.write(html)
    print('  ✓ %-34s %5.0f KB' % (fname, os.path.getsize(out) / 1024))
    return out


# ── 화면 사진 넣기 ────────────────────────────────────────────────
# 이 컨테이너의 Pillow(파이썬 이미지 라이브러리)가 깨져 있어서
# 대신 ImageMagick 의 convert 명령으로 크기를 줄이고 jpeg 로 바꾼다.
import base64, subprocess, tempfile

def shot(name, width, cap=None):
    """manual/<name>.png 를 width 픽셀 폭으로 줄여 문서 안에 박아 넣는다."""
    src = os.path.join(HERE, 'manual', name + '.png')
    if not os.path.exists(src):
        return '<p class="sub">(사진 없음: %s)</p>' % name
    tmp = tempfile.mktemp(suffix='.jpg')
    subprocess.run(['/usr/bin/convert', src,
                    '-resize', '%dx' % (width * 2),
                    '-quality', '72', tmp], check=True)
    with open(tmp, 'rb') as f:
        b64 = base64.b64encode(f.read()).decode()
    os.unlink(tmp)
    img = ('<img src="data:image/jpeg;base64,%s" width="%d" '
           'style="display:block;border:1px solid #DDE2EC;border-radius:10px">'
           % (b64, width))
    if cap:
        img += '<div class="shotcap">%s</div>' % cap
    return '<figure class="shot">%s</figure>' % img


SHOT_CSS = """
  .shot{ margin:0; }
  .shotcap{ font-size:13px; color:#5E6472; margin-top:7px; line-height:1.6; }
  .shots{ display:grid; grid-template-columns:1fr 1fr; gap:22px 20px; margin:0 0 22px; }
  @media(max-width:520px){ .shots{ grid-template-columns:1fr; } }
"""

CSS = CSS + SHOT_CSS
