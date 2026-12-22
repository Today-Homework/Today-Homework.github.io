# -*- coding: utf-8 -*-
"""개인정보 수집·이용 동의서 — 한 달 시범운영용.

처음에는 '그냥 쓴다'로 썼는데, 선생님께 한 달만 우리 반에서 해 보자고
제안하기로 해서 다시 썼다. 보호자 입장에서 제일 궁금한 것은
「언제 끝나나」와 「끝나면 자료는 어떻게 되나」라서 그 둘을 맨 앞에 뒀다.

학생 나이가 섞여 있어 한 장으로 둘 다 받는다. 맨 아래에서
「만 14세 이상 / 미만」을 먼저 고르게 하고, 미만이면 보호자 칸이
반드시 필요하다는 것을 그 자리에서 알려 준다.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _새양식 import page

BODY = """
<h2>한 달만 해 봅니다</h2>
<p>종이로 숙제를 검사하던 것을 앱으로 바꿔 보려고 합니다. 다만 바로 바꾸는 것이 아니라
<b>한 달 동안 저희 반에서만 써 보고</b>, 괜찮은지 보호자님과 선생님께 여쭤본 뒤에
계속할지 정하려고 합니다.</p>
<div class="rows">
  <div class="row"><div class="k">기간</div>
    <div class="v"><span class="fill" style="min-width:90px;">&nbsp;</span> 월
      <span class="fill" style="min-width:50px;">&nbsp;</span> 일부터 <b>한 달</b>
      <small>끝나는 날: <span class="fill" style="min-width:90px;">&nbsp;</span> 월
      <span class="fill" style="min-width:50px;">&nbsp;</span> 일</small></div></div>
  <div class="row"><div class="k">대상</div>
    <div class="v"><span class="fill" style="min-width:150px;">&nbsp;</span> 반 학생만
      <small>다른 반은 지금처럼 종이로 합니다</small></div></div>
  <div class="row"><div class="k">끝난 뒤</div>
    <div class="v">계속할지 그만둘지 정해서 <b>따로 알려 드립니다</b>
      <small>그만두기로 하면 그동안 쌓인 사진과 기록을 전부 지웁니다</small></div></div>
</div>
<div class="note">
  <b>한 달이 지나도 저절로 계속되지 않습니다.</b>
  계속 쓰기로 정해지면 그때 다시 안내드리고 <b>동의를 새로 받습니다.</b>
  이 종이로 받는 동의는 이번 한 달에 대한 것입니다.
</div>

<h2>어떤 앱인가요</h2>
<p>학생이 숙제를 <b>사진으로 찍어 올리면</b> 선생님이 보고 「승인」 또는 「다시」를 누릅니다.
숙제 검사 도장을 대신하는 것이라고 보시면 됩니다.</p>
<div class="rows">
  <div class="row"><div class="k">주소</div><div class="v">https://today-homework.web.app</div></div>
  <div class="row"><div class="k">설치</div><div class="v">필요 없습니다<small>주소로 들어가면 바로 씁니다. 휴대폰·태블릿·컴퓨터 모두 됩니다</small></div></div>
  <div class="row"><div class="k">만든 사람</div><div class="v">같은 반 학생 김주원
    <small>학원에서 산 프로그램이 아니라, 학생이 만들어 선생님께 제안한 것입니다</small></div></div>
</div>

<h2>무엇을 받나요</h2>
<div class="rows">
  <div class="row"><div class="k">학생 이름<br>비밀번호</div>
    <div class="v">계정을 구분하고 본인을 확인하는 데 씁니다<small>꼭 필요합니다</small></div></div>
  <div class="row"><div class="k">숙제 사진<br>선생님께 쪽지</div>
    <div class="v">숙제를 내고 확인하는 데 씁니다<small>쪽지는 안 써도 됩니다</small></div></div>
  <div class="row"><div class="k">보호자 성함<br>연락처</div>
    <div class="v">보호자께서 동의하셨다는 것을 남기는 데 씁니다<small>학생이 만 14세 미만일 때만 받습니다</small></div></div>
</div>

<div class="note">
  <b>사진에 대해 미리 알려 드립니다.</b><br>
  숙제 사진에 학생의 글씨와 이름, 경우에 따라 얼굴이 함께 담길 수 있습니다.
</div>

<p class="sub">주민등록번호, 집 주소, 학생 전화번호, 위치 정보, 연락처 목록, 기기 정보는
<b>받지 않습니다.</b> 광고나 마케팅에 쓰지 않으며, 바깥 분석 도구를 넣지 않았습니다.</p>

<h2>누가 볼 수 있나요</h2>
<div class="seegrid">
  <div class="see"><div class="mark">볼 수 있음</div>
    <div class="who">학생 본인</div><div class="what">자기가 낸 숙제와 사진</div></div>
  <div class="see"><div class="mark">볼 수 있음</div>
    <div class="who">담당 선생님</div><div class="what">자기 반 학생이 낸 숙제와 사진</div></div>
  <div class="see no"><div class="mark">볼 수 없음</div>
    <div class="who">같은 반 다른 학생</div><div class="what">친구가 낸 것은 보이지 않습니다</div></div>
  <div class="see no"><div class="mark">볼 수 없음</div>
    <div class="who">다른 반 선생님</div><div class="what">담당이 아니면 보이지 않습니다</div></div>
</div>
<div class="key">
  <b>이것은 약속이 아니라 서버가 막고 있는 것입니다.</b>
  앱을 고치거나 다른 방법으로 요청해도 서버가 거절합니다.
  비밀번호는 되돌릴 수 없는 형태로 보관되어 <b>만든 사람도 볼 수 없습니다.</b>
</div>

<h2>어디에 두고 언제 지우나요</h2>
<div class="rows">
  <div class="row"><div class="k">보관하는 곳</div>
    <div class="v">구글에서 제공하는 파이어베이스(Firebase)<small>자료 보관과 계정 인증을 Google LLC에 위탁합니다</small></div></div>
  <div class="row"><div class="k">서버 위치</div>
    <div class="v">대한민국 서울<small>개인정보가 나라 밖으로 나가지 않습니다</small></div></div>
  <div class="row"><div class="k">지우는 때</div>
    <div class="v">① 한 달이 끝나고 <b>그만두기로 하면 전부</b><br>
      ② 중간에 동의를 철회하시면 <b>그 학생 자료를 즉시</b><br>
      ③ 수업을 그만두시면 <b>즉시</b>
      <small>따로 보관 기간을 두지 않습니다. 백업도 남기지 않아 한 번 지우면 되살릴 수 없습니다</small></div></div>
</div>

<h2>보호자님의 권리</h2>
<ul>
  <li><b>한 달 중간에도 언제든 그만두실 수 있습니다.</b> 말씀만 주시면 그 학생은 바로 빼 드리고
      자료를 지웁니다. 끝날 때까지 기다리실 필요 없습니다.</li>
  <li>자녀의 정보를 <b>보거나, 고치거나, 지워 달라</b>고 요구하실 수 있습니다.</li>
  <li><b>처음부터 동의하지 않으셔도 됩니다.</b> 그 경우 그 학생은 지금까지처럼 종이로 숙제를 검사하며,
      <b>어떤 불이익도 없습니다.</b> 성적이나 수업 참여와 아무 상관이 없습니다.</li>
</ul>

<h2>동의 확인</h2>
<p class="sub">아래 세 칸을 채워 학생 편에 보내 주시거나, 사진으로 찍어 보내 주셔도 됩니다.</p>

<div class="step">
  <span class="num">1단계</span>
  <div class="pick">
    <span class="box">☐ </span> 학생이 <b>만 14세 이상</b>입니다<br>
    <span class="box">☐ </span> 학생이 <b>만 14세 미만</b>입니다
    <span class="tail">— 「개인정보 보호법」 제22조의2에 따라 보호자 동의가 반드시 필요합니다</span>
  </div>
</div>

<div class="step">
  <span class="num">2단계</span>
  <div class="pick">
    <span class="box">☐ </span> 위 내용을 확인하였으며, <b>한 달 시범운영 동안</b>의 개인정보 수집·이용에 <b>동의합니다</b><br>
    <span class="box">☐ </span> <b>동의하지 않습니다</b>
  </div>
</div>

<div class="step">
  <span class="num">3단계</span>
  <div class="signbox">
    <p class="line">학생 이름 <span class="fill" style="min-width:170px;">&nbsp;</span></p>
    <p class="line">보호자 성함 <span class="fill" style="min-width:170px;">&nbsp;</span>
       <span class="tail">(서명 또는 인)</span></p>
    <p class="line">보호자 연락처 <span class="fill" style="min-width:170px;">&nbsp;</span></p>
    <p class="line">날짜 <span class="fill" style="min-width:70px;">&nbsp;</span> 년
       <span class="fill" style="min-width:50px;">&nbsp;</span> 월
       <span class="fill" style="min-width:50px;">&nbsp;</span> 일</p>
  </div>
  <p class="sub" style="margin-top:10px;">만 14세 미만이면 보호자 성함·연락처·서명을 <b>반드시</b> 채워 주세요.
  만 14세 이상이면 학생 이름과 날짜만 채우셔도 됩니다.</p>
</div>

<h2>문의</h2>
<p>김주원 · kimnui2012@gmail.com<br>
<span class="sub">궁금한 점은 담당 선생님께 말씀하셔도 됩니다.
개인정보처리방침 전문은 앱 안 「마이페이지 &gt; 개인정보처리방침」에서 언제든 보실 수 있습니다.</span></p>
"""

page('동의서.html',
     '개인정보 수집·이용 동의서',
     '「오늘의 숙제」 한 달 시범운영',
     '숙제 제출 앱을 한 달 동안 저희 반에서만 써 보려고 합니다. 그에 대한 보호자 동의서입니다.',
     '<b>이 문서는</b> — 보호자께서 읽으시고, 맨 아래 세 칸에 표시해 회신해 주시는 종이입니다. '
     '읽는 데 2분, 쓰는 데 1분이면 됩니다.',
     BODY)
