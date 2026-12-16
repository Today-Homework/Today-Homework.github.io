# -*- coding: utf-8 -*-
"""새 양식 문서 7~8: 문제 해결 안내 · 운영 안내"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _새양식 import page, TODAY

# ═══════════════════════════════════════════════ 7. 문제 해결 안내
page('문제해결_안내.html',
 '문제 해결 안내',
 '곤란할 때',
 '자주 생기는 일과, 그때 무엇을 누르면 되는지 모았습니다.',
 '<b>누가</b> 선생님 · 학생 누구나 &nbsp;|&nbsp; <b>언제</b> 뭔가 안 될 때 '
 '&nbsp;|&nbsp; <b>왜</b> 연락하기 전에 대부분 여기서 해결되니까',
 """
<div class="key">
  <b>먼저 이것부터.</b> 거의 모든 문제는 이 둘 중 하나로 풀립니다.<br>
  ① 화면을 아래로 당겨 새로고침 &nbsp; ② 로그아웃했다가 다시 로그인
</div>

<h2>로그인</h2>
<div class="rows">
  <div class="row"><div class="k">비밀번호를 잊었어요</div><div class="v">
    <b>학생</b> — 선생님께 말씀드리면 학생 명단에서 새로 발급해 주십니다.<br>
    <b>선생님</b> — 아래 연락처로 말씀해 주세요. 직접 되돌리는 기능은 일부러 넣지 않았습니다.
    <small>메일이나 문자로 비밀번호를 보내는 기능이 없어서, 그 경로로 계정을 빼앗길 일도 없습니다.</small></div></div>
  <div class="row"><div class="k">아이디가 틀렸대요</div><div class="v">
    앞뒤에 빈칸이 들어갔는지 보세요. 휴대폰 자판이 첫 글자를 대문자로 바꾸는 경우도 많습니다.</div></div>
  <div class="row"><div class="k">첫 비밀번호 화면을 놓쳤어요</div><div class="v">
    선생님이 학생 명단에서 다시 발급하시면 됩니다.</div></div>
</div>

<h2>사진 올리기</h2>
<div class="rows">
  <div class="row"><div class="k">올라가다 멈춰요</div><div class="v">
    인터넷이 약한 곳일 수 있습니다. 와이파이를 끄고 데이터로, 또는 그 반대로 바꿔 보세요.</div></div>
  <div class="row"><div class="k">「사진 올리기」를 눌러도 아무 일이 없어요</div><div class="v">
    브라우저가 사진첩 접근을 막고 있을 수 있습니다. 휴대폰 설정 → 브라우저 → 사진 권한을 켜 주세요.</div></div>
  <div class="row"><div class="k">사진이 돌아가 있어요</div><div class="v">
    보는 데는 문제가 없습니다. 많이 불편하시면 다시 찍어 올려 주세요.</div></div>
  <div class="row"><div class="k">글씨가 안 읽혀요</div><div class="v">
    밝은 데서 그림자 없이 다시 찍어 주세요. 선생님은 「다시」를 눌러 재제출을 요청하시면 됩니다.</div></div>
  <div class="row"><div class="k">제출을 취소하고 싶어요</div><div class="v">
    승인되기 전이면 사진을 지우고 다시 올릴 수 있습니다.</div></div>
</div>

<h2>화면이 이상할 때</h2>
<div class="rows">
  <div class="row"><div class="k">숙제가 안 보여요</div><div class="v">
    ① 아직 안 내셨을 수 있습니다. ② 다른 반에 들어가 있을 수 있습니다.
    ③ 화면을 당겨 새로고침해 보세요.</div></div>
  <div class="row"><div class="k">공지가 안 보여요</div><div class="v">
    공지는 올린 뒤 바로 뜹니다. 안 보이면 새로고침해 주세요.</div></div>
  <div class="row"><div class="k">글자가 너무 작거나 커요</div><div class="v">
    브라우저 확대·축소가 바뀌어 있을 수 있습니다. 브라우저 메뉴에서 100%로 맞춰 주세요.</div></div>
  <div class="row"><div class="k">화면이 하얗게만 나와요</div><div class="v">
    브라우저를 완전히 닫았다가 다시 열어 주세요. 그래도 그러면 연락 주세요.</div></div>
</div>

<h2>계정 관리</h2>
<div class="rows">
  <div class="row"><div class="k">학생이 학원을 그만뒀어요</div><div class="v">
    학생 명단에서 내보내면 됩니다. 그 학생의 사진과 기록도 같이 지워집니다.</div></div>
  <div class="row"><div class="k">반 이름을 바꾸고 싶어요</div><div class="v">
    반 설정에서 바꿀 수 있습니다. 학생들에게는 바로 반영됩니다.</div></div>
  <div class="row"><div class="k">학생 이름을 잘못 넣었어요</div><div class="v">
    학생 명단에서 고칠 수 있습니다. 아이디는 바뀌지 않습니다.</div></div>
  <div class="row"><div class="k">반을 통째로 지우고 싶어요</div><div class="v">
    지우면 그 반의 숙제와 제출물이 전부 사라지고 <b>되돌릴 수 없습니다.</b> 먼저 한 번 더 확인해 주세요.</div></div>
</div>

<h2>이건 원래 안 됩니다</h2>
<p>고장이 아니라 처음부터 넣지 않은 기능입니다.</p>
<ul>
  <li><b>비밀번호 찾기 메일</b> — 넣지 않았습니다. 선생님이 재발급해 주셔야 합니다.</li>
  <li><b>알림(푸시)</b> — 숙제가 올라와도 휴대폰 알림이 오지 않습니다. 직접 들어와서 보셔야 합니다.</li>
  <li><b>오프라인</b> — 인터넷 없이는 쓸 수 없습니다.</li>
  <li><b>지운 것 되살리기</b> — 백업을 두지 않습니다. 지우면 끝입니다.</li>
  <li><b>보호자 계정</b> — 따로 없습니다. 학생 계정으로 같이 보시면 됩니다.</li>
</ul>

<h2>그래도 안 될 때</h2>
<p>연락 주실 때 아래 셋만 알려 주시면 훨씬 빨리 찾습니다.</p>
<div class="rows">
  <div class="row"><div class="k">① 무엇을 했나</div><div class="v">「숙제를 열고 사진 올리기를 눌렀다」처럼</div></div>
  <div class="row"><div class="k">② 무엇이 떴나</div><div class="v">화면을 찍어서 보내 주시면 가장 좋습니다</div></div>
  <div class="row"><div class="k">③ 무엇으로 했나</div><div class="v">아이폰인지 안드로이드인지, 컴퓨터인지</div></div>
</div>
<p class="sub">김주원 / kimnui2012@gmail.com</p>
""")

# ═══════════════════════════════════════════════════ 8. 운영 안내
page('운영_안내.html',
 '운영 안내',
 '인수인계',
 '이 앱이 무엇으로 만들어졌고, 고치거나 올릴 때 무엇을 건드리는지 적었습니다.',
 '<b>누가</b> 나중에 이 앱을 맡게 될 사람 &nbsp;|&nbsp; <b>언제</b> 고치거나 다시 올려야 할 때 '
 '&nbsp;|&nbsp; <b>왜</b> 만든 사람이 없어도 돌아가게 하려고',
 """
<h2>한 줄 요약</h2>
<div class="key">
  HTML 파일 <b>하나</b>입니다. 그 안에 화면·디자인·동작이 전부 들어 있습니다.
  자료만 구글 Firebase 서버에 둡니다.
</div>

<h2>무엇으로 만들었나</h2>
<div class="rows">
  <div class="row"><div class="k">앱 본체</div><div class="v"><code>오늘의숙제.html</code> 파일 하나
    <small>약 39만 글자, 1만 줄. 화면 20개. 따로 빌드하거나 설치할 것이 없습니다.</small></div></div>
  <div class="row"><div class="k">쓰는 기술</div><div class="v">순수 HTML · CSS · 자바스크립트
    <small>React 같은 프레임워크를 쓰지 않았습니다. 브라우저만 있으면 열립니다.</small></div></div>
  <div class="row"><div class="k">자료 보관</div><div class="v">Firebase Cloud Firestore (서울)</div></div>
  <div class="row"><div class="k">주소 제공</div><div class="v">Firebase Hosting</div></div>
  <div class="row"><div class="k">프로젝트 이름</div><div class="v"><code>today-homework</code></div></div>
  <div class="row"><div class="k">주소</div><div class="v">https://today-homework.web.app</div></div>
</div>

<h2>파일이 어디 있나</h2>
<div class="rows">
  <div class="row"><div class="k">오늘의숙제.html</div><div class="v">앱 본체. 여기만 고치면 됩니다.</div></div>
  <div class="row"><div class="k">index.html</div><div class="v">위 파일의 사본. 내용이 똑같아야 합니다.</div></div>
  <div class="row"><div class="k">deploy/public/index.html</div><div class="v">올릴 때 쓰는 사본. 역시 내용이 똑같아야 합니다.</div></div>
  <div class="row"><div class="k">firestore.rules</div><div class="v">누가 무엇을 볼 수 있는지 정한 서버 규칙</div></div>
  <div class="row"><div class="k">파일럿/검사/</div><div class="v">자동 검사 11종. 고친 뒤에는 이걸 돌려 봅니다.</div></div>
  <div class="row"><div class="k">파일럿/보고자료/</div><div class="v">이 문서들과 만드는 스크립트</div></div>
</div>
<div class="note">
  <b>사본 세 개는 반드시 같아야 합니다.</b> 하나만 고치고 올리면 화면과 서버가 어긋납니다.
  올리기 전에 세 파일의 크기가 같은지 꼭 확인하세요.
</div>

<h2>고쳐서 다시 올리는 순서</h2>
<div class="step"><span class="num">1</span>
  <p><code>오늘의숙제.html</code>을 고칩니다.</p></div>
<div class="step"><span class="num">2</span>
  <p>같은 내용을 <code>index.html</code>과 <code>deploy/public/index.html</code>에 복사합니다.</p></div>
<div class="step"><span class="num">3</span>
  <p>검사를 돌립니다. <code>파일럿/검사/runall.sh</code> — 223가지가 전부 통과해야 합니다.</p></div>
<div class="step"><span class="num">4</span>
  <p>올립니다. <code>cd deploy &amp;&amp; firebase deploy --only hosting --project today-homework</code></p></div>
<div class="step"><span class="num">5</span>
  <p>주소를 열어 실제로 바뀌었는지 눈으로 확인합니다.</p></div>

<h2>서버 규칙을 바꿀 때</h2>
<p><code>firestore.rules</code>를 고친 뒤 올립니다.
<code>firebase deploy --only firestore:rules --project today-homework</code></p>
<p>이 규칙이 안전의 핵심입니다. 느슨하게 바꾸면 다른 반 자료가 열립니다.
바꾸기 전에 <code>파일럿/검사/attack.js</code>를 꼭 돌려 보세요 — 남의 자료에 손대는 상황을 15가지 시험합니다.</p>

<h2>관리자 모드</h2>
<p>공지를 올리고 전체 현황을 보는 화면입니다. 평소에는 보이지 않습니다.</p>
<div class="rows">
  <div class="row"><div class="k">여는 법</div><div class="v">로그인 화면의 「만나서 반가워요」 글자를 다섯 번 누르면 비밀번호 칸이 뜹니다.</div></div>
  <div class="row"><div class="k">비밀번호</div><div class="v">이 문서에 적지 않습니다. 따로 전달합니다.
    <small>처음 쓰실 때 반드시 바꾸세요.</small></div></div>
  <div class="row"><div class="k">할 수 있는 것</div><div class="v">공지 올리기·지우기, 서버 사용 현황 보기(사진 장수, 쌓인 용량)</div></div>
</div>

<h2>전부 지우고 처음부터 시작하기</h2>
<p>시험 삼아 넣었던 계정과 사진을 싹 지우고 싶을 때 씁니다.</p>
<p><code>reset/</code> 폴더에 두 개의 스크립트가 있습니다.</p>
<div class="rows">
  <div class="row"><div class="k">delete-all-users.js</div><div class="v">계정·반·숙제·제출물을 전부 지웁니다</div></div>
  <div class="row"><div class="k">set-password.js</div><div class="v">특정 계정의 비밀번호를 다시 정합니다</div></div>
</div>
<div class="note">
  <b>되돌릴 수 없습니다.</b> 실제 사용을 시작한 뒤에는 절대 돌리지 마세요.
</div>

<h2>검사 11종</h2>
<div class="rows">
  <div class="row"><div class="k">e2e2</div><div class="v">가입과 로그인</div></div>
  <div class="row"><div class="k">e2e5 · e2e6</div><div class="v">반 만들기, 학생 계정 발급</div></div>
  <div class="row"><div class="k">e2e7</div><div class="v">숙제 내기와 목록</div></div>
  <div class="row"><div class="k">e2e8 · e2e9</div><div class="v">달력, 마이페이지</div></div>
  <div class="row"><div class="k">e2e10</div><div class="v">첫 사용 안내(투어)</div></div>
  <div class="row"><div class="k">e2e11</div><div class="v">사진 올리기부터 승인까지 전체 흐름</div></div>
  <div class="row"><div class="k">e2e12</div><div class="v">공지</div></div>
  <div class="row"><div class="k">e2e13</div><div class="v">관리자 모드와 서버 현황</div></div>
  <div class="row"><div class="k">attack</div><div class="v">남의 자료를 건드리려는 시도 15가지</div></div>
</div>
<p class="sub">전부 자동입니다. 브라우저를 프로그램이 직접 눌러 가며 확인합니다.
사람이 손으로 확인할 필요가 없습니다.</p>

<h2>앞으로 하면 좋을 것</h2>
<div class="rows">
  <div class="row"><div class="k">알림</div><div class="v">숙제가 올라오면 휴대폰에 알림이 가게. 지금은 없습니다.</div></div>
  <div class="row"><div class="k">앱 안 동의 화면</div><div class="v">지금은 종이 동의서로 받습니다. 가입할 때 앱에서 받게 하면 더 깔끔합니다.</div></div>
  <div class="row"><div class="k">짧은 주소</div><div class="v">today-homework.web.app 대신 외우기 쉬운 주소</div></div>
</div>

<h2>연락처</h2>
<div class="rows">
  <div class="row"><div class="k">만든 사람</div><div class="v">김주원</div></div>
  <div class="row"><div class="k">메일</div><div class="v">kimnui2012@gmail.com</div></div>
  <div class="row"><div class="k">이 문서 날짜</div><div class="v">""" + TODAY + """</div></div>
</div>
""")
