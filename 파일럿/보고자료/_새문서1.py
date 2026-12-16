# -*- coding: utf-8 -*-
"""새 양식 문서 1~4: 한 장 요약 · 보호자 안내문 · 개인정보 처리방침 · 개인정보와 안전 장치"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _새양식 import page, shot, TODAY, HERE

# ═══════════════════════════════════════════════════════════ 1. 한 장 요약
page('한장요약.html',
 '오늘의 숙제 — 한 장 요약',
 '제안',
 '숙제를 사진으로 내고, 선생님이 눌러서 확인하는 웹앱입니다.',
 '<b>누가</b> 학원 선생님 · 원장님 &nbsp;|&nbsp; <b>언제</b> 도입을 정하기 전에 '
 '&nbsp;|&nbsp; <b>왜</b> 이 앱이 무엇이고 무엇을 바꾸는지 한 장으로 보려고',
 """
<h2>지금 무엇이 불편한가</h2>
<div class="rows">
  <div class="row"><div class="k">숙제를 냈는지</div><div class="v">종이로 받으면 다음 수업까지 모릅니다.
    <small>그래서 안 한 학생을 그 자리에서야 알게 됩니다.</small></div></div>
  <div class="row"><div class="k">누가 안 냈는지</div><div class="v">명단을 따로 적어 두지 않으면 셈이 안 됩니다.</div></div>
  <div class="row"><div class="k">보호자 연락</div><div class="v">물어볼 때마다 기억에 의존해 답하게 됩니다.</div></div>
</div>

<h2>어떻게 푸나</h2>
<p>학생은 휴대폰으로 숙제 사진을 찍어 올립니다. 선생님은 올라온 사진을 보고
<b>승인</b> 또는 <b>다시</b>를 누릅니다. 그게 전부입니다.</p>
<div class="key">
  <b>설치할 앱이 없습니다.</b> 주소만 열면 됩니다.
  아이폰·안드로이드·컴퓨터 어디서나 같은 화면이 뜹니다.
</div>

<h2>누가 무엇을 하나</h2>
<div class="rows">
  <div class="row"><div class="k">선생님</div><div class="v">반 만들기 · 학생 계정 발급 · 숙제 내기 · 제출물 확인 · 공지
    <small>학생 계정은 선생님이 이름만 넣으면 아이디와 첫 비밀번호가 자동으로 만들어집니다.</small></div></div>
  <div class="row"><div class="k">학생</div><div class="v">숙제 보기 · 사진 올리기 · 승인 확인 · 달력으로 지난 기록 보기</div></div>
  <div class="row"><div class="k">보호자</div><div class="v">따로 계정이 없습니다. 학생 계정으로 같이 보시면 됩니다.</div></div>
</div>

<h2>지금 어디까지 되어 있나</h2>
<div class="rows">
  <div class="row"><div class="k">만들기</div><div class="v">끝났습니다. 20개 화면이 모두 동작합니다.</div></div>
  <div class="row"><div class="k">검사</div><div class="v">자동 검사 223가지를 돌려 전부 통과했습니다.
    <small>로그인, 사진 올리기, 승인, 달력, 권한, 공격 상황까지 포함합니다.</small></div></div>
  <div class="row"><div class="k">주소</div><div class="v">today-homework.web.app — 지금 열면 바로 쓸 수 있습니다.</div></div>
  <div class="row"><div class="k">서버</div><div class="v">구글 Firebase, 서울 지역. 한국 안에 데이터가 있습니다.</div></div>
</div>

<h2>안전은 어떻게 보나</h2>
<ul>
  <li>통신은 전부 암호화됩니다(HTTPS). 중간에서 사진을 가로챌 수 없습니다.</li>
  <li>서버에 <b>누가 무엇을 볼 수 있는지 규칙</b>을 걸어 두었습니다. 다른 반 학생의 사진은 주소를 알아도 열리지 않습니다.</li>
  <li>비밀번호는 원래 글자 그대로 저장하지 않습니다.</li>
  <li>수업을 그만두거나 계정을 지우면 사진과 기록이 바로 지워집니다.</li>
</ul>
<p class="sub">자세한 내용은 「개인정보와 안전 장치」 문서에 있습니다.</p>

<h2>쓰기 시작하려면</h2>
<div class="step"><span class="num">1</span>
  <p>보호자께 「동의서」를 받습니다. 만 14세 미만 학생은 법으로 보호자 동의가 필요합니다.</p></div>
<div class="step"><span class="num">2</span>
  <p>선생님 계정을 만들고 반을 만듭니다. 5분이면 됩니다.</p></div>
<div class="step"><span class="num">3</span>
  <p>학생 이름을 넣으면 계정이 발급됩니다. 그 종이를 학생에게 나눠 줍니다.</p></div>
<div class="step"><span class="num">4</span>
  <p>첫 숙제를 냅니다. 이때부터 바로 돌아갑니다.</p></div>

<div class="note">
  <b>한 가지만 기억하시면 됩니다.</b> 잘못 눌러도 되돌릴 수 있습니다.
  숙제는 지울 수 있고, 승인도 다시 바꿀 수 있습니다.
</div>
""")

# ═══════════════════════════════════════════════════════ 2. 보호자 안내문
with open(os.path.join(HERE, '보호자안내문.txt'), 'w', encoding='utf-8') as f:
    f.write("""[오늘의 숙제] 보호자님께 안내드립니다

안녕하세요. 이번 학기부터 숙제 확인을 웹앱으로 해 보려고 합니다.

■ 무엇인가요
학생이 휴대폰으로 숙제 사진을 찍어 올리면, 선생님이 보고 확인을 눌러 주는 앱입니다.
주소만 열면 되고, 따로 설치하실 것은 없습니다.

   주소: https://today-homework.web.app

■ 무엇이 좋아지나요
· 숙제를 냈는지 집에서도 바로 보입니다.
· 지난 숙제가 달력에 남아서, 한 달치를 한눈에 볼 수 있습니다.
· 선생님 공지가 앱 안에 뜹니다.

■ 무엇을 받나요
· 학생 이름, 로그인 아이디와 비밀번호
· 숙제 사진, 선생님께 남기는 쪽지(선택), 제출 시각
· 만 14세 미만 학생이 직접 가입하는 경우에만 보호자 성함과 연락처
  (학생 계정은 보통 선생님이 만들어 주셔서, 이 칸은 나오지 않습니다)
그 외에는 받지 않습니다. 주민번호, 주소, 학생 전화번호, 위치 정보는 앱에 넣지 않습니다.

■ 누가 볼 수 있나요
· 학생 본인과 담당 선생님만 봅니다.
· 다른 반 학생은 볼 수 없습니다. 같은 반 학생끼리도 서로의 사진은 볼 수 없습니다.

■ 어디에 두나요
구글 Firebase 서버(서울)에 보관합니다. 통신은 전부 암호화됩니다.
수업을 그만두시거나 계정을 지우시면 사진과 기록이 바로 지워집니다.

■ 동의가 필요합니다
만 14세 미만 학생은 「개인정보 보호법」 제22조의2에 따라 보호자 동의가 필요합니다.
별도로 드리는 동의서에 표시해 주시면 됩니다.
동의하지 않으셔도 괜찮습니다. 그 경우 지금처럼 종이로 숙제를 받습니다.

■ 언제든 요청하실 수 있습니다
· 어떤 정보가 들어 있는지 보여 달라
· 틀린 것을 고쳐 달라
· 전부 지워 달라
말씀해 주시면 바로 처리해 드립니다.

문의: 김주원 (kimnui2012@gmail.com)
""" + TODAY + "\n")
print('  ✓ 보호자안내문.txt')

# ═══════════════════════════════════════════════ 3. 개인정보 처리방침
page('개인정보처리방침.html',
 '개인정보 처리방침',
 '필수 문서',
 '「오늘의 숙제」가 어떤 정보를 받아 어디에 두고 언제 지우는지 적은 문서입니다.',
 '<b>누가</b> 보호자 · 학생 · 선생님 누구나 &nbsp;|&nbsp; <b>언제</b> 궁금할 때 아무 때나 '
 '&nbsp;|&nbsp; <b>왜</b> 법으로 공개해야 하고, 무엇보다 알 권리가 있어서',
 """
<div class="key">
  이 방침은 앱 안에서도 그대로 볼 수 있습니다. 「마이페이지 → 개인정보 처리방침」
</div>

<h2>1. 무엇을 받나요</h2>
<div class="rows">
  <div class="row"><div class="k">계정을 만들 때</div><div class="v">이름, 로그인 아이디, 비밀번호</div></div>
  <div class="row"><div class="k">숙제를 낼 때</div><div class="v">숙제 사진, 선생님께 남기는 쪽지, 올린 시각
    <small>쪽지는 안 써도 됩니다.</small></div></div>
  <div class="row"><div class="k">저절로 쌓이는 것</div><div class="v">가입한 때, 동의한 때, 참여한 반, 승인·반려 기록</div></div>
  <div class="row"><div class="k">만 14세 미만이<br>직접 가입할 때</div><div class="v">보호자 성함과 연락처
    <small>법으로 보호자 동의를 확인해야 해서 받습니다. 학생 계정은 선생님이 만들어 주시므로
    이 칸이 나오지 않습니다.</small></div></div>
</div>
<p><b>받지 않는 것</b> — 주민등록번호, 집 주소, 학생 전화번호, 위치 정보,
연락처 목록, 기기 식별자, 결제 정보. 앱에 넣는 칸 자체가 없습니다.</p>

<h2>2. 왜 받나요</h2>
<ul>
  <li>이름·아이디·비밀번호 — 누가 로그인했는지 가리려고</li>
  <li>숙제 사진과 쪽지 — 선생님이 보고 확인하려고</li>
  <li>승인 기록 — 학생과 보호자가 지난 숙제를 다시 보려고</li>
  <li>보호자 성함·연락처 — 만 14세 미만 동의를 확인하려고</li>
</ul>
<p>이 셋 말고 다른 데는 쓰지 않습니다. 광고에 쓰지 않고, 팔지 않습니다.</p>

<h2>3. 누가 볼 수 있나요</h2>
<div class="seegrid">
  <div class="see"><div class="mark">볼 수 있음</div>
    <div class="who">학생 본인</div><div class="what">자기 숙제, 자기 사진, 자기 기록</div></div>
  <div class="see"><div class="mark">볼 수 있음</div>
    <div class="who">담당 선생님</div><div class="what">자기 반 학생의 이름과 제출물</div></div>
  <div class="see no"><div class="mark">볼 수 없음</div>
    <div class="who">다른 반 학생·선생님</div><div class="what">주소를 알아도 서버가 막습니다</div></div>
  <div class="see no"><div class="mark">볼 수 없음</div>
    <div class="who">같은 반 다른 학생</div><div class="what">서로의 사진은 열리지 않습니다</div></div>
</div>
<p>보호자께는 따로 계정을 드리지 않습니다. 학생 계정으로 같이 보시면 됩니다.</p>

<h2>4. 어디에 두나요</h2>
<div class="rows">
  <div class="row"><div class="k">서버</div><div class="v">구글 Firebase (Cloud Firestore)</div></div>
  <div class="row"><div class="k">위치</div><div class="v">서울 (asia-northeast3) — 한국 안입니다</div></div>
  <div class="row"><div class="k">통신</div><div class="v">전부 암호화 (HTTPS)</div></div>
</div>
<p>서버 운영은 구글에 맡기고 있습니다(처리위탁). 구글은 저장과 전송만 맡고,
안의 내용을 다른 데 쓰지 않습니다.</p>

<h2>5. 언제 지우나요</h2>
<ul>
  <li>앱을 쓰는 동안 보관합니다.</li>
  <li><b>계정을 지우거나 수업을 그만두면 즉시</b> 사진과 기록을 지웁니다.</li>
  <li>선생님이 숙제를 지우면 그 숙제에 달린 제출물도 같이 지워집니다.</li>
</ul>
<p>따로 백업해 두지 않습니다. 지우면 되살릴 수 없습니다.</p>

<h2>6. 무엇을 요청하실 수 있나요</h2>
<ul>
  <li>어떤 정보가 들어 있는지 보여 달라 (열람)</li>
  <li>틀린 것을 고쳐 달라 (정정)</li>
  <li>지워 달라 (삭제)</li>
  <li>쓰지 말아 달라 (처리정지)</li>
</ul>
<p>아래 연락처로 말씀해 주시면 처리해 드립니다. 만 14세 미만 학생은 보호자께서 대신 요청하실 수 있습니다.</p>

<h2>7. 만 14세 미만 학생</h2>
<p>「개인정보 보호법」 제22조의2에 따라 보호자 동의를 받고 가입합니다.
동의서로 받고 있으며, 동의하지 않으시면 가입하지 않습니다.</p>

<h2>8. 안전을 위해 해 둔 것</h2>
<ul>
  <li>통신 암호화 (HTTPS)</li>
  <li>서버에 접근 규칙을 걸어, 자기 반 바깥 자료는 요청해도 거절됩니다</li>
  <li>비밀번호는 원래 글자 그대로 저장하지 않습니다</li>
  <li>관리자 기능은 따로 비밀번호를 넣어야 열립니다</li>
</ul>

<h2>9. 쿠키·추적</h2>
<p>광고용 쿠키나 추적 도구를 쓰지 않습니다. 로그인 상태를 기억하는 데만 씁니다.</p>

<h2>10. 바뀌면 알려 드립니다</h2>
<p>이 방침이 바뀌면 앱 공지로 알려 드립니다. 중요한 내용이 바뀌면 다시 동의를 받습니다.</p>

<h2>문의</h2>
<div class="rows">
  <div class="row"><div class="k">만든 사람</div><div class="v">김주원</div></div>
  <div class="row"><div class="k">메일</div><div class="v">kimnui2012@gmail.com</div></div>
  <div class="row"><div class="k">이 방침 날짜</div><div class="v">""" + TODAY + """</div></div>
</div>
""")

# ═══════════════════════════════════════ 4. 개인정보와 안전 장치
page('개인정보와_안전장치.html',
 '개인정보와 안전 장치',
 '기술 설명',
 '어떤 정보가 서버 어디에 어떤 모양으로 들어가고, 무엇이 그것을 지키는지 적었습니다.',
 '<b>누가</b> 자세히 확인하고 싶은 선생님·원장님 &nbsp;|&nbsp; <b>언제</b> 도입을 결정하기 전 '
 '&nbsp;|&nbsp; <b>왜</b> 「안전합니다」라는 말 대신 무엇이 어떻게 막는지 보려고',
 """
<h2>서버에 들어 있는 것 전부</h2>
<p>앱이 서버에 만드는 자료는 네 묶음뿐입니다. 이 밖의 자료는 없습니다.</p>
<div class="rows">
  <div class="row"><div class="k">users</div><div class="v">계정
    <small>이름 · 아이디 · 비밀번호(변환된 값) · 역할(학생/선생님) · 가입한 때 · 동의한 때
    · 만 14세 미만이 직접 가입한 경우에만 보호자 성함과 연락처</small></div></div>
  <div class="row"><div class="k">classes</div><div class="v">반
    <small>반 이름 · 담당 선생님 · 학생 명단</small></div></div>
  <div class="row"><div class="k">homeworks</div><div class="v">숙제
    <small>제목 · 설명 · 마감일 · 낸 선생님</small></div></div>
  <div class="row"><div class="k">submissions</div><div class="v">제출물
    <small>학생 · 숙제 · 사진 · 쪽지 · 올린 시각 · 상태(기다림/승인/다시)</small></div></div>
</div>
<div class="note">
  <b>사진은 어떻게 들어가나요.</b> 휴대폰에서 찍은 원본을 그대로 올리지 않습니다.
  앱이 긴 쪽을 1280픽셀로 줄이고 다시 압축합니다. 공책 사진 한 장이 보통 200KB 정도가 됩니다.
  글씨는 읽히면서 용량은 10분의 1 아래로 줄어듭니다.
</div>

<h2>막는 장치 네 가지</h2>

<h3>1. 통신 암호화</h3>
<p>주소가 <b>https</b>로 시작합니다. 휴대폰에서 서버까지 가는 모든 내용이 암호화되어,
같은 와이파이에 있는 사람도 사진을 들여다볼 수 없습니다.</p>

<h3>2. 서버 쪽 접근 규칙</h3>
<p>가장 중요한 장치입니다. 화면에서 버튼을 숨기는 것만으로는 막은 게 아닙니다.
브라우저 주소창에 직접 쳐 넣거나 프로그램으로 요청하면 그냥 열리기 때문입니다.</p>
<p>그래서 <b>서버 자체에</b> 규칙을 걸어 두었습니다.</p>
<div class="rows">
  <div class="row"><div class="k">반 자료</div><div class="v">그 반의 담당 선생님이거나 그 반 학생일 때만 읽힙니다</div></div>
  <div class="row"><div class="k">제출물</div><div class="v">올린 본인과 담당 선생님만 읽힙니다</div></div>
  <div class="row"><div class="k">제출물 수정</div><div class="v">올린 본인만 고칠 수 있고, 상태(승인/다시)는 선생님만 바꿉니다</div></div>
  <div class="row"><div class="k">공지</div><div class="v">로그인한 사람이, 자기 이름으로만 올릴 수 있습니다</div></div>
</div>
<p class="sub">규칙은 <code>firestore.rules</code> 파일에 들어 있고, 서버가 모든 요청마다 이 규칙을 확인합니다.
앱을 거치지 않고 직접 요청해도 똑같이 거절됩니다.</p>

<h3>3. 비밀번호</h3>
<p>비밀번호를 원래 글자 그대로 저장하지 않습니다. 정해진 방법으로 다른 값으로 바꿔서 넣고,
로그인할 때는 그 값끼리 맞춰 봅니다. 그래서 자료를 통째로 들여다봐도 비밀번호를 알 수 없습니다.</p>
<div class="note">
  <b>다만 솔직하게.</b> 이 방식은 은행에서 쓰는 수준은 아닙니다.
  학원 숙제 앱에 맞춘 정도이고, 그래서 <b>다른 곳에서 쓰는 비밀번호를 그대로 쓰지 마시라고</b>
  앱 안에서도 안내합니다.
</div>

<h3>4. 관리자 기능 분리</h3>
<p>공지를 올리거나 전체 현황을 보는 관리자 화면은 평소에 보이지 않습니다.
정해진 자리를 다섯 번 눌러야 비밀번호 입력창이 뜨고, 그걸 맞춰야 열립니다.</p>

<h2>검사로 확인한 것</h2>
<p>「막았다고 생각한 것」과 「실제로 막히는 것」은 다릅니다. 그래서 자동 검사를 만들어
매번 돌려 봅니다. 지금 223가지이고, 전부 통과합니다.</p>
<div class="rows">
  <div class="row"><div class="k">기능 검사</div><div class="v">로그인, 반 만들기, 숙제 내기, 사진 올리기, 승인, 달력, 공지, 안내 투어
    <small>사람이 쓰는 순서 그대로 브라우저를 자동으로 조작해서 확인합니다.</small></div></div>
  <div class="row"><div class="k">공격 검사</div><div class="v">남의 반 자료를 직접 요청하기, 남의 제출물 고치기,
      로그인 안 한 채로 쓰기, 남의 이름으로 공지 올리기
    <small>전부 서버가 거절하는 것을 확인했습니다.</small></div></div>
</div>

<h2>못 하는 것 · 한계</h2>
<div class="rows">
  <div class="row"><div class="k">사진 내용은 못 봅니다</div><div class="v">숙제를 제대로 했는지는 선생님이 보셔야 합니다. 앱은 판단하지 않습니다.</div></div>
  <div class="row"><div class="k">백업이 없습니다</div><div class="v">지우면 되살릴 수 없습니다. 이건 일부러 그렇게 두었습니다 — 남겨 두지 않는 것이 더 안전해서입니다.</div></div>
  <div class="row"><div class="k">비밀번호 찾기가 없습니다</div><div class="v">잊으면 선생님이 다시 발급해 주셔야 합니다. 메일이나 문자로 보내는 기능을 넣지 않았습니다.</div></div>
  <div class="row"><div class="k">인터넷이 있어야 합니다</div><div class="v">오프라인으로는 쓸 수 없습니다.</div></div>
</div>

<h2>문제가 생기면</h2>
<p>자료가 새어 나간 것으로 보이면, 확인하는 대로 선생님과 보호자께 알리고
어떤 자료가 얼마나 영향을 받았는지 그대로 말씀드립니다. 숨기지 않습니다.</p>
<p class="sub">연락처 — 김주원 / kimnui2012@gmail.com</p>
""")
