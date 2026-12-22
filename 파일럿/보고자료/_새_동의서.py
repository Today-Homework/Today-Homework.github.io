# -*- coding: utf-8 -*-
"""개인정보 수집·이용 동의서 — 한 달 시범운영용, 한 장.

세 장짜리로 먼저 썼다가 줄였다. 보호자가 받아서 읽고 서명하는 종이다.
세 장이면 안 읽고 서명하거나, 아예 안 돌아온다. 한 장에 들어가도록
문장을 줄이고 글자도 조금 줄였다. 자세한 내용은 개인정보처리방침에 있고,
여기서는 그쪽을 가리키기만 한다.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _새양식 import page

TIGHT = """<style>
  /* 한 장에 들어가야 한다. 보호자가 받아서 그 자리에서 읽고 서명하는 종이라
     두 장이면 뒷장을 안 보거나 아예 안 돌아온다. 이름-내용 줄(.rows)은
     칸 사이 여백이 커서 전부 한 줄 글로 바꿨다. */
  body{ font-size:13px; line-height:1.52; padding:22px 22px 24px; max-width:690px; }
  h1{ font-size:23px; margin-bottom:3px; }
  .lede{ font-size:13px; margin-bottom:10px; }
  .forwho{ padding:8px 14px; margin-bottom:14px; font-size:12.5px; line-height:1.5; }
  h2{ font-size:15px; margin:13px 0 5px; padding-bottom:4px; border-bottom-width:1.5px; }
  p{ margin:0 0 6px; }
  ul{ margin:0 0 6px; padding-left:18px; } li{ margin-bottom:3px; }
  .note{ padding:8px 13px; margin-bottom:9px; font-size:12.5px; line-height:1.5; }
  .cl{ margin:0 0 5px; }
  .cl b{ color:#15264A; }
  .cl small{ color:#6B7280; font-size:11.5px; }
  .sub{ font-size:11.5px; line-height:1.5; }
  .step{ margin-bottom:9px; }
  .step .num{ font-size:11px; padding:1px 8px; margin-bottom:4px; }
  .pick{ font-size:13.5px; line-height:1.85; }
  .pick .box{ font-size:15px; margin-right:4px; }
  .pick .tail{ font-size:11.5px; }
  .signbox{ padding:13px 16px; border-radius:10px; }
  .signbox .line{ margin-bottom:13px; font-size:13.5px; }
  footer{ margin-top:16px; padding-top:8px; font-size:11px; }
  @page{ margin:11mm 12mm; }
  /* 기본 양식의 인쇄 규칙보다 이 규칙이 뒤에 와서 여백이 그대로 남았다.
     인쇄할 때는 @page 여백만 쓰고 본문 여백은 뺀다. 이 44px 차이로
     한 줄이 둘째 장으로 넘어갔다. */
  @media print{ body{ padding:0 !important; } }
</style>"""

BODY = TIGHT + """
<h2>한 달만 해 봅니다</h2>
<p class="cl"><b>무엇을</b> — 숙제를 사진으로 찍어 올리면 선생님이 확인하는 앱
(today-homework.web.app). 설치할 것 없습니다.
<small>만든 사람은 같은 반 학생 김주원입니다. 학원이 산 프로그램이 아닙니다.</small></p>
<p class="cl"><b>기간</b> — <span class="fill" style="min-width:55px;">&nbsp;</span> 월
<span class="fill" style="min-width:40px;">&nbsp;</span> 일부터 <b>한 달</b>
(끝: <span class="fill" style="min-width:55px;">&nbsp;</span> 월
<span class="fill" style="min-width:40px;">&nbsp;</span> 일)</p>
<p class="cl"><b>대상</b> — <span class="fill" style="min-width:110px;">&nbsp;</span> 반 학생만.
다른 반은 지금처럼 종이로 합니다.</p>
<p class="cl"><b>끝난 뒤</b> — 계속할지 그만둘지 정해서 알려 드립니다.
그만두면 쌓인 사진과 기록을 전부 지웁니다.</p>
<div class="note"><b>한 달이 지나도 저절로 계속되지 않습니다.</b>
계속 쓰기로 정해지면 다시 안내드리고 <b>동의를 새로 받습니다.</b></div>

<h2>무엇을 받고, 누가 보고, 언제 지우나요</h2>
<p class="cl"><b>받는 것</b> — 학생 이름, 비밀번호, 숙제 사진, 선생님께 남기는 쪽지(선택).
만 14세 미만이 직접 가입할 때만 보호자 성함·연락처.
<small>주민등록번호·주소·전화번호·위치 정보는 받지 않습니다. 광고에 쓰지 않습니다.</small></p>
<p class="cl"><b>보는 사람</b> — <b>학생 본인과 담당 선생님만.</b> 같은 반 친구도, 다른 반 선생님도 볼 수 없습니다.
<small>약속이 아니라 서버가 막습니다. 비밀번호는 만든 사람도 볼 수 없는 형태로 보관합니다.</small></p>
<p class="cl"><b>두는 곳</b> — 구글 파이어베이스, 대한민국 서울. 나라 밖으로 나가지 않습니다.</p>
<p class="cl"><b>지우는 때</b> — ① 끝나고 그만두면 ② 동의를 철회하시면 ③ 수업을 그만두시면 — <b>모두 즉시.</b>
<small>보관 기간을 따로 두지 않고 백업도 남기지 않습니다. 숙제 사진에는 학생의 글씨와 이름, 경우에 따라 얼굴이 담길 수 있습니다.</small></p>

<h2>보호자님의 권리</h2>
<ul>
  <li><b>한 달 중간에도 언제든 그만두실 수 있습니다.</b> 말씀만 주시면 바로 빼 드리고 자료를 지웁니다.</li>
  <li>자녀의 정보를 보거나, 고치거나, 지워 달라고 요구하실 수 있습니다.</li>
  <li><b>동의하지 않으셔도 됩니다.</b> 종이로 숙제를 검사하며 <b>어떤 불이익도 없습니다.</b></li>
</ul>

<h2>동의 확인</h2>
<div class="step">
  <span class="num">1단계</span>
  <div class="pick">
    <span class="box">☐ </span> 학생이 <b>만 14세 이상</b>입니다 &nbsp;&nbsp;&nbsp;
    <span class="box">☐ </span> 학생이 <b>만 14세 미만</b>입니다
    <span class="tail">— 법에 따라 보호자 동의 필수</span>
  </div>
</div>
<div class="step">
  <span class="num">2단계</span>
  <div class="pick">
    <span class="box">☐ </span> <b>한 달 시범운영 동안</b>의 개인정보 수집·이용에 <b>동의합니다</b> &nbsp;&nbsp;&nbsp;
    <span class="box">☐ </span> <b>동의하지 않습니다</b>
  </div>
</div>
<div class="step">
  <span class="num">3단계</span>
  <div class="signbox">
    <p class="line">학생 이름 <span class="fill" style="min-width:140px;">&nbsp;</span>&nbsp;&nbsp;&nbsp;
       날짜 <span class="fill" style="min-width:50px;">&nbsp;</span> 년
       <span class="fill" style="min-width:40px;">&nbsp;</span> 월
       <span class="fill" style="min-width:40px;">&nbsp;</span> 일</p>
    <p class="line">보호자 성함 <span class="fill" style="min-width:140px;">&nbsp;</span>
       <span class="tail">(서명 또는 인)</span>&nbsp;&nbsp;&nbsp;
       연락처 <span class="fill" style="min-width:130px;">&nbsp;</span></p>
  </div>
  <p class="sub" style="margin-top:6px;">만 14세 미만이면 보호자 성함·연락처·서명을 <b>반드시</b> 채워 주세요.
  이상이면 학생 이름과 날짜만 채우셔도 됩니다. &nbsp;문의 — 김주원 kimnui2012@gmail.com</p>
</div>
"""

page('동의서.html',
     '개인정보 수집·이용 동의서',
     '「오늘의 숙제」 한 달 시범운영',
     '숙제 제출 앱을 한 달 동안 저희 반에서만 써 보려고 합니다.',
     '<b>이 문서는</b> — 읽으시고 맨 아래 세 칸에 표시해 회신해 주시는 종이입니다. '
     '자세한 내용은 앱 안 「마이페이지 &gt; 개인정보처리방침」에 있습니다.',
     BODY)
