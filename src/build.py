import json, os, html
HERE=os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
OUT=os.path.dirname(HERE)
SITE='https://filtermatch-kr.github.io'
import datetime
DATE=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).strftime('%Y-%m-%d')
D=json.load(open('data.json'))
from guides import REF,BRAND_INTRO,GUIDES,ABOUT
SRC={
 'd1':{'n':'다나와 공기청정기 필터 기획전','u':'https://plan.danawa.com/info/?nPlanSeq=12133'},
 'w1':{'n':'다나와 위닉스 제로 시리즈 필터 총정리','u':'https://plan.danawa.com/info/index.php?nPlanSeq=8185'},
 'w2':{'n':'다나와 위닉스 타워 시리즈 필터 총정리','u':'https://plan.danawa.com/info/index.php?nPlanSeq=8184'},
 'w3':{'n':'다나와 위닉스 필터 기획전','u':'https://plan.danawa.com/info/index.php?nPlanSeq=8406'},
 'wg':{'n':'G마켓 위닉스 본사직영관','u':'https://www.gmarket.co.kr/n/brandshop/winix/all?p=1'},
 'ss':{'n':'삼성전자서비스 부품 쇼핑','u':'https://www.samsungsvc.co.kr/shop/product/0000005431'},
 'cu':{'n':'SSG 상품 정보','u':'https://m.ssg.com/item/itemView.ssg?itemId=1000690568473'},
 'cx':{'n':'SSG 상품 정보','u':'https://www.ssg.com/item/itemView.ssg?itemId=1000039670565'},
 's7':{'n':'다나와 삼성 블루스카이 필터 총정리','u':'https://plan.danawa.com/info/?nPlanSeq=7894'},
 's8':{'n':'다나와 삼성 비스포크 큐브에어 필터 정리','u':'https://plan.danawa.com/info/?nPlanSeq=7892'},
 'sa':{'n':'다나와 CFX-A100D 상품 정보','u':'https://prod.danawa.com/info/?pcode=3788002'},
 'l1':{'n':'다나와 LG 퓨리케어 시리즈 필터 총정리','u':'https://plan.danawa.com/info/?nPlanSeq=7895'},
 'l2':{'n':'다나와 공기청정기 필터 기획전 (LG)','u':'https://plan.danawa.com/info/?nPlanSeq=8406'},
 'sw1':{'n':'삼성닷컴 HAF-HIM 필터','u':'https://www.samsung.com/sec/kitchen-accessories/accessories-haf-him-d2c/HAF-HIM'},
 'sw2':{'n':'삼성전자서비스 HAF-HIN','u':'https://www.samsungsvc.co.kr/shop/product/0000144546'},
 'sw3':{'n':'삼성전자서비스 HAF-CIN','u':'https://www.samsungsvc.co.kr/shop/product/0000006127'},
 'sw4':{'n':'삼성전자서비스 HAFIN1','u':'https://www.samsungsvc.co.kr/shop/product/0000005038'},
 'c1':{'n':'11번가 판매 페이지','u':'https://www.11st.co.kr/products/2672658170'},
 'c2':{'n':'11번가 판매 페이지','u':'https://www.11st.co.kr/products/2698444332'},
 'c3':{'n':'11번가 판매 페이지','u':'https://www.11st.co.kr/products/2761776515'},
 'c4':{'n':'11번가 판매 페이지','u':'https://www.11st.co.kr/products/1508737991'},
 'c5':{'n':'11번가 판매 페이지','u':'https://www.11st.co.kr/products/1821279257'},
 'c6':{'n':'11번가 판매 페이지','u':'https://www.11st.co.kr/products/8660422772'},
 'c7':{'n':'11번가 판매 페이지','u':'https://www.11st.co.kr/products/2697055386'},
 'l3':{'n':'다나와 LG 퓨리케어 필터 기획전','u':'https://plan.danawa.com/info/index.php?nPlanSeq=7896'},
 'dy1':{'n':'다이슨코리아 공식몰 360º 글라스 헤파+탄소 필터','u':'https://www.dyson.co.kr/360-glass-hepa-carbon-air-purifier-filter'},
 'dy2':{'n':'다이슨코리아 공식몰 헤파 H13 필터','u':'https://www.dyson.co.kr/hepa-h13-filter-972132-01'},
 'dy3':{'n':'다이슨코리아 공기청정기 필터 안내','u':'https://www.dyson.co.kr/support/purifier-filter'},
 'dy4':{'n':'다이슨코리아 공식몰 활성 탄소 필터(BP03)','u':'https://www.dyson.co.kr/activated-carbon-filter-972133-03'},
 'xm1':{'n':'Xiaomi 공식 — 4 Lite 필터 사양','u':'https://www.mi.com/global/product/xiaomi-smart-air-purifier-4-lite-filter/specs/'},
 'xm2':{'n':'Xiaomi 공식 — 공기청정기 4 필터 사양','u':'https://www.mi.com/global/product/xiaomi-smart-air-purifier-4-filter/specs/'},
 'xm3':{'n':'Mi Store 스위스 — 샤오미 공기청정기 교체 필터 호환표','u':'https://helpcenter.mi-store.ch/en/support/solutions/articles/77000601066-which-replacement-filter-is-compatible-with-my-air-purifier-'},
 'ss2':{'n':'삼성전자서비스 부품 쇼핑 — 큐브 초미세청정 집진필터(CFX-H180D)','u':'https://www.samsungsvc.co.kr/shop/product/0000029352'},
 'ss3':{'n':'삼성전자서비스 부품 쇼핑 — 공기청정기 집진필터(CFX-H101D)','u':'https://www.samsungsvc.co.kr/shop/product/0000012367'},
 'ss4':{'n':'삼성전자서비스 부품 쇼핑 — 공기청정기 필터(CFX-2HSA)','u':'https://www.samsungsvc.co.kr/shop/product/0000008004'},
 'wg2':{'n':'G마켓 위닉스 본사직영 필터 상품','u':'https://item.gmarket.co.kr/Item?goodsCode=2606258195'},
 'lg4':{'n':'LG전자 공식몰 — 에어로타워/에어로퍼니처 매연 특화필터','u':'https://www.lge.co.kr/care-accessories/hydro/adq75133534'},
 'cw1':{'n':'쿠팡 판매 페이지 (AP-3018B 호환)','u':'https://www.coupang.com/vp/products/8551233641'},
 'cw2':{'n':'쿠팡 판매 페이지 (APMS-0815C 호환)','u':'https://www.coupang.com/vp/products/176030506'},
 'cw3':{'n':'쿠팡 판매 페이지 (AP-1013F 호환)','u':'https://www.coupang.com/vp/products/8549522215'},
 'cw4':{'n':'11번가 판매 페이지 (APT-1014E 호환)','u':'https://m.11st.co.kr/products/6657778948'},
 'cu2':{'n':'쿠쿠몰 공기청정기 필터(AC-T툴 호환) ACF-TMT20','u':'https://www.cuckoo.co.kr/mall/productView?productNo=4623'},
 'cu3':{'n':'쿠쿠몰 공기청정기 필터(AC-28AH툴 전용) ACF-AHMT10','u':'https://www.cuckoo.co.kr/mall/productView?productNo=7461'},
 'cu4':{'n':'쿠쿠몰 공기청정기 필터(AC-R툴 호환) ACF-RMT10','u':'https://www.cuckoo.co.kr/mall/productView?productNo=5416'},
 'ss5':{'n':'삼성전자서비스 부품 쇼핑 — 공기청정기 필터(CFX-2FSA)','u':'https://www.samsungsvc.co.kr/shop/product/0000005432'},
 'lg5':{'n':'LG전자 고객지원 — 공기청정기 필터 종류와 등급','u':'https://www.lge.co.kr/support/solutions-20151419829672'},
 'wx1':{'n':'위닉스 공식몰 — 타워 프라임 필터세트 플러스(CAF-N0P5)','u':'https://www.winix.com/product/1456'},
}
os.makedirs(OUT+'/assets',exist_ok=True); os.makedirs(OUT+'/brand',exist_ok=True); os.makedirs(OUT+'/guide',exist_ok=True)
open(OUT+'/assets/data.js','w').write('window.FM_DATA='+json.dumps(D,ensure_ascii=False,indent=0)+';\nwindow.FM_SRC='+json.dumps(SRC,ensure_ascii=False)+';\n')
for f in ['style.css','app.js']: open(OUT+'/assets/'+f,'w').write(open(f).read())
open(OUT+'/.nojekyll','w').write('')
open(OUT+'/ads.txt','w').write('google.com, pub-6864552472625149, DIRECT, f08c47fec0942fa0\n')
BR=[('samsung','삼성전자','삼성','삼성 공기청정기 필터 찾기 — 블루스카이·큐브 모델별 필터 코드',
  ['블루스카이·큐브 시리즈의 필터 코드는 대부분 <b>CFX-</b>로 시작합니다.','같은 블루스카이라도 숫자(3000, 5000, 7000)와 평형에 따라 필터가 다릅니다.','삼성닷컴의 필터 찾기는 정확한 모델명이 있어야 하니, 본체 라벨의 모델명(예: AX…)을 먼저 확인하세요.']),
 ('lg','LG전자','LG','LG 공기청정기 필터 찾기 — 퓨리케어 360˚ 모델별 필터 코드',
  ['퓨리케어 360˚ 필터는 V·G·H·M7 등 종류별로 코드가 다릅니다.','LG전자는 호환 필터 사용으로 생긴 고장에는 무상 A/S를 받을 수 없다고 안내합니다.','LG전자는 호환 필터를 쓰면 필터 수명 센서로 남은 수명을 정확히 확인하기 어려울 수 있다고 안내합니다.']),
 ('winix','위닉스','위닉스','위닉스 공기청정기 필터 찾기 — 제로·타워 모델별 필터 코드',
  ['위닉스 필터 코드는 <b>CAF-</b>로 시작합니다.','같은 이름이라도 연식에 따라 필터가 다릅니다. 제로 플러스는 17·18년형(CAF-B0S4)과 19·20년형(CAF-H0S6)이 다르고, 제로 2.0도 18년형과 19년형이 다릅니다.','타워 XQ 역시 17년형과 19년형 필터가 다르니 본체 라벨의 연식을 확인하세요.']),
 ('cuckoo','쿠쿠전자','쿠쿠','쿠쿠 공기청정기 필터 찾기 — 모델별 필터 코드',
  ['쿠쿠 공기청정기 모델명은 <b>AC-</b>로, 필터 코드는 <b>ACF-</b> 또는 <b>ACFS-</b>로 시작합니다.','판매처에서는 필터 모양별로 W툴·U툴·X툴처럼 부르기도 합니다.','모델명 끝 글자(색상·옵션)가 달라도 같은 필터를 쓰는 경우가 많지만, 구매 전 판매 페이지의 적용 모델을 꼭 확인하세요.']),
 ('xiaomi','샤오미','샤오미','샤오미 공기청정기 필터 찾기 — 미에어·스마트 공기청정기 4 필터 코드',
  ['샤오미 필터 모델명은 M8R-FLH, M17-FLP-GL처럼 <b>M…-FL…</b> 형태입니다. 본체 모델명과는 다른 번호입니다.','이름에 같은 "4"가 들어가도 공기청정기 4와 4 Lite 필터는 지름과 높이가 달라 서로 맞지 않습니다.','필터 잔여 수명은 Xiaomi Home 앱에서 확인할 수 있습니다.']),
 ('dyson','다이슨','다이슨','다이슨 공기청정기 필터 찾기 — TP·HP·PH·BP 모델별 정품 필터 품번',
  ['다이슨 정품 필터 품번은 965432-01처럼 <b>숫자 6자리-2자리</b> 형태입니다.','필터는 제품 이름보다 <b>모델 코드</b>(TP04, HP09, PH04, BP03 등)로 고르는 편이 정확합니다.','빅+콰이엇과 허쉬젯 컴팩트는 헤파 필터와 탄소 필터를 따로 바꿉니다.'])]
e=html.escape
def nav(cur):
    items=[('/','홈')]+[('/brand/%s.html'%s,short) for s,b,short,t,tips in BR]+[('/water.html','정수기'),('/guide/','가이드'),('/about.html','소개')]
    links=''.join('<a href="%s"%s>%s</a>'%(u,' aria-current="page"' if u==cur else '',n) for u,n in items)
    return '<header class="nav"><a class="logo" href="/">필터<span>맞춤</span></a><nav aria-label="브랜드">%s</nav></header>'%links
FOOT='''<footer class="band"><div class="wrap">
<p>필터 코드는 다나와 기획전, 제조사 공식 판매처 등 공개 자료를 옮겨 정리했습니다(%s 확인). 각 카드에 출처를 달았습니다.</p>
<p>이 사이트는 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다. '쿠팡에서 보기'를 누르면 쿠팡 상품 페이지로 이동합니다.</p>
<p>이 사이트는 각 제조사와 관계가 없으며, 구매 전 판매 페이지의 적용 모델을 꼭 확인하세요.</p>
<p><a href="/about.html">사이트 소개</a> · <a href="/guide/">필터 가이드</a> · <a href="/privacy.html">개인정보처리방침</a></p>
</div></footer>'''%DATE
def head(title,desc,path):
    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}{path}">
<meta name="google-adsense-account" content="ca-pub-6864552472625149">
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-6864552472625149" crossorigin="anonymous"></script>
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website"><meta property="og:url" content="{SITE}{path}">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/pretendard@1.3.9/dist/web/static/pretendard.min.css">
<link rel="stylesheet" href="/assets/style.css?v={VER}">
</head>'''
CYCLE='''<section class="band cyc" id="cycle"><div class="wrap">
<h2>다음 교체일 계산</h2>
<div class="cycbox"><div>
<div class="fld"><label for="sel">필터</label><select id="sel"></select></div>
<div class="fld"><label for="last">마지막 교체일</label><input id="last" type="date"></div>
<div class="fld"><label for="per">교체 주기 (설명서 기준으로 고르세요)</label>
<select id="per"><option value="3">3개월</option><option value="6" selected>6개월</option><option value="9">9개월</option><option value="12">12개월</option></select></div>
</div><div aria-live="polite"><div class="big" id="next"><small>다음 교체 예정일</small>날짜를 입력하세요</div><div class="dleft" id="dleft"></div></div></div>
<p class="note">입력한 날짜는 이 기기의 브라우저에만 저장되고 서버로 보내지 않습니다.</p>
</div></section>'''
GUIDE='''<section class="band"><div class="wrap info">
<div><h3>모델명은 어디에 있나요</h3><ul><li>본체 뒷면·바닥의 정격 라벨</li><li>필터 덮개 안쪽 스티커</li><li>설명서 표지, 제품 상자 바코드 옆</li></ul></div>
<div><h3>제조사 필터 vs 호환 필터</h3><p>호환 필터는 값이 싸지만 보증 기간 중이라면 제조사 필터가 안전합니다. 제조사에 따라 호환 필터 사용으로 생긴 고장은 무상 A/S에서 빠질 수 있습니다.</p></div>
<div><h3>꼭 확인하세요</h3><p>같은 시리즈라도 연식·평형에 따라 필터가 다를 수 있습니다. 구매 전 본체 라벨의 모델명과 판매 페이지의 적용 모델을 한 번 더 맞춰 보세요.</p></div>
</div></section>'''
def card(d,i):
    s=SRC.get(d['s'])
    buy=d.get('l') or 'https://www.coupang.com/np/search?q='+urllib.parse.quote(d['c'])
    src='<div class="src">출처: <a href="%s" rel="nofollow noopener">%s</a></div>'%(e(s['u']),e(s['n'])) if s else ''
    return f'''<article class="lab">
    <div class="b">{e(d['b'])}</div><h3 class="m">{e(d['m'])}</h3>
    <div class="code"><small>필터 코드</small>{e(d['c'])}</div>
    <span class="tag {d['t']}">{'제조사 필터 코드' if d['t']=='o' else '호환 필터'}</span>
    <div class="n">{e(d['n'])}</div>
    {src}
    <div class="acts"><a href="{e(buy)}" rel="nofollow sponsored noopener">쿠팡에서 보기</a><button type="button" data-i="{i}">교체일 계산</button></div>
  </article>'''
def cards(kind,brand=''):
    L=[d for d in D if d.get('k','공기청정기')==kind]
    return [card(d,i) for i,d in enumerate(L) if not brand or d['b']==brand]
import urllib.parse
def page(path,brand,title,desc,h1,lead,extra,chips,kind='공기청정기'):
    cs=cards(kind,brand); rt=(brand+' '+kind+' 필터') if brand else kind+' 필터 전체'
    return head(title,desc,path)+f'''
<body data-brand="{e(brand)}" data-kind="{e(kind)}">
{nav(path)}
<section class="band top"><div class="wrap">
{extra}
<h1>{h1}</h1>
<p>{lead}</p>
<form class="search" id="f" role="search"><input id="q" type="search" placeholder="시리즈명 또는 필터 코드" autocomplete="off" aria-label="검색어"><button type="submit">찾기</button></form>
<div class="chips" id="chips">{chips}</div>
</div></section>
<main class="band"><div class="wrap"><p class="note" style="margin:0 0 14px">이 페이지의 구매 링크는 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다.</p><h2 id="rt">{e(rt)}</h2><div class="count" id="cnt">{len(cs)}건</div><div class="res" id="res">{''.join(cs)}</div></div></main>
'''
import hashlib
VER=hashlib.md5((json.dumps(D,ensure_ascii=False)+open('app.js').read()+open('style.css').read()).encode()).hexdigest()[:8]
def refs(keys):
    if not keys: return ''
    return '<h3 class="refh">참고 자료</h3><ul class="refs">'+''.join('<li><a href="%s" rel="nofollow noopener">%s</a></li>'%(e(REF[k][1]),e(REF[k][0])) for k in keys)+'</ul>'
GLINKS='<section class="band"><div class="wrap"><h2>필터 가이드</h2><ul class="glist">'+''.join('<li><a href="/guide/%s.html">%s</a><p>%s</p></li>'%(g['slug'],e(g['title']),e(g['desc'])) for g in GUIDES)+'</ul></div></section>\n'
def tail(mid=''):
    return mid+CYCLE+GUIDE+GLINKS+FOOT+'\n<script src="/assets/data.js?v=%s"></script>\n<script src="/assets/app.js?v=%s"></script>\n</body>\n</html>\n'%(VER,VER)
AIR=[d for d in D if d.get('k','공기청정기')=='공기청정기']; WAT=[d for d in D if d.get('k')=='정수기']
cnt={b:sum(1 for d in AIR if d['b']==b) for b in {d['b'] for d in AIR}}
idx=page('/','', '필터맞춤 — 공기청정기 필터 호환 찾기','공기청정기 시리즈명이나 필터 코드를 넣으면 맞는 교체 필터 코드를 찾아 줍니다. 삼성·LG·위닉스·쿠쿠 등 %d개 모델군, 다음 교체일 계산까지.'%len(D),
 '내 공기청정기에 맞는 필터,<br>이름만 넣으면 끝','제품 시리즈명이나 필터 코드를 입력하세요. 예: 블루스카이 3000, 퓨리케어, 제로 S, CFX-G100D','','')
idx=idx.replace('<div class="chips" id="chips"></div>','<div class="chips" id="chips"></div><p class="note">브랜드별 정리: '+' · '.join('<a href="/brand/%s.html">%s (%d)</a>'%(s,short,cnt.get(b,0)) for s,b,short,t,tips in BR)+' · <a href="/water.html">정수기 필터 (%d)</a></p>'%len(WAT))
open(OUT+'/index.html','w').write(idx+tail())
for s,b,short,t,tips in BR:
    path='/brand/%s.html'%s
    chips=''.join('<a href="/brand/%s.html"%s>%s</a>'%(s2,' aria-current="page"' if s2==s else '',sh2) for s2,b2,sh2,t2,tp2 in BR)
    desc='%s 공기청정기 모델별 교체 필터 코드 %d건을 정리했습니다. 시리즈명이나 필터 코드로 검색하고 다음 교체일도 계산해 보세요.'%(short,cnt[b])
    tipshtml='<section class="band"><div class="wrap"><h2>%s 필터 고를 때 알아 둘 점</h2><ul>%s</ul></div></section>\n'%(short,''.join('<li>%s</li>'%x for x in tips))
    ib,ir=BRAND_INTRO[s]
    tipshtml='<section class="band"><div class="wrap doc art">'+ib+refs(ir)+'</div></section>\n'+tipshtml
    p=page(path,b,t,desc,'%s 공기청정기 필터 찾기'%short,'%s 공기청정기 시리즈명이나 필터 코드를 입력하세요. 아래 목록은 모델별 교체 필터 코드입니다.'%short,'<div class="crumb"><a href="/">홈</a> › %s</div>'%short,chips)
    open(OUT+path,'w').write(p+tail(tipshtml))
wtips='<section class="band"><div class="wrap"><h2>정수기 필터 고를 때 알아 둘 점</h2><ul><li>국내 정수기는 렌탈이 많아 방문 관리로 필터를 바꾸는 경우가 많습니다. 이 목록은 직접 교체하는 자가관리 정수기와 냉장고 정수기용입니다.</li><li>삼성 정수기는 12개월 또는 1,500리터를 쓰면 SmartThings 앱으로 교체 시기를 알려 줍니다. 필터 교체 알림이 뜨면 필터 2개를 함께 바꿔야 하는 모델도 있습니다.</li><li>호환 필터 세트는 판매처가 적용 모델을 표기한 제품입니다. 정품이 아니므로 구매 전 적용 모델과 필터 개수를 꼭 확인하세요.</li><li>필터 단계별 역할과 교체 주기는 <a href="/guide/water-filter-cycle.html">정수기 필터 종류와 교체 주기</a>에 정리했습니다.</li></ul></div></section>\n'
wp=page('/water.html','','정수기 필터 찾기 — 삼성·코웨이·쿠쿠 모델별 교체 필터','정수기·냉장고 정수기 모델별 교체 필터 코드 %d건. 삼성 HAF-HIM·HAF-CIN부터 코웨이·쿠쿠·청호 호환 필터 세트까지 검색하고 다음 교체일을 계산하세요.'%len(WAT),'정수기 필터 찾기','정수기 모델명이나 필터 코드를 입력하세요. 예: HAF-HIM, CHP-8100, 냉장고','<div class="crumb"><a href="/">홈</a> › 정수기</div>','','정수기')
open(OUT+'/water.html','w').write(wp+tail(wtips))
priv=head('개인정보처리방침 — 필터맞춤','필터맞춤 개인정보처리방침','/privacy.html')+'''
<body>'''+nav('/privacy.html')+'''
<main class="band"><div class="wrap doc">
<h1>개인정보처리방침</h1>
<p>시행일: 2026-12-09 (광고 쿠키 안내 추가)</p>
<h2>1. 수집하는 정보</h2>
<p>필터맞춤은 회원가입이 없으며, 이름·연락처 등 개인정보를 받지 않습니다.</p>
<h2>2. 기기에만 저장되는 정보</h2>
<p>'다음 교체일 계산'에 입력한 필터와 날짜는 이용자 브라우저의 로컬 저장소에만 남고 서버로 보내지 않습니다. 브라우저의 사이트 데이터를 지우면 함께 삭제됩니다.</p>
<h2>3. 외부 서비스</h2>
<ul><li>이 사이트는 GitHub Pages에서 운영되며, GitHub가 접속 기록(IP 주소 등)을 보안 목적으로 처리할 수 있습니다.</li>
<li>'쿠팡에서 보기'는 쿠팡 파트너스 링크입니다. 누르면 쿠팡으로 이동하며, 이후의 정보 처리는 쿠팡의 방침을 따릅니다.</li>
<li>이 사이트는 Google AdSense 광고를 게재할 수 있습니다. Google을 포함한 제3자 광고 사업자는 쿠키를 사용해 이용자가 이 사이트와 다른 사이트를 방문한 기록을 바탕으로 광고를 게재할 수 있습니다.</li>
<li>Google의 광고 쿠키 사용으로 Google과 파트너는 이용자의 방문 기록을 바탕으로 광고를 보여 줄 수 있습니다. 맞춤 광고는 <a href="https://adssettings.google.com" rel="noopener">Google 광고 설정</a>에서 끌 수 있으며, 자세한 내용은 <a href="https://policies.google.com/technologies/ads?hl=ko" rel="noopener">Google 광고 정책</a>에서 확인할 수 있습니다.</li></ul>
<h2>4. 방침 변경</h2>
<p>내용이 바뀌면 이 페이지에 시행일과 함께 알립니다.</p>
</div></main>
'''+FOOT+'\n</body>\n</html>\n'
open(OUT+'/privacy.html','w').write(priv)
def art(path,title,desc,crumb,inner):
    return head(title,desc,path)+'\n<body>'+nav(path)+'\n<main class="band"><div class="wrap doc art">'+crumb+inner+'</div></main>\n'+FOOT+'\n</body>\n</html>\n'
for g in GUIDES:
    path='/guide/%s.html'%g['slug']
    others=''.join('<li><a href="/guide/%s.html">%s</a></li>'%(o['slug'],e(o['title'])) for o in GUIDES if o is not g)
    inner='<h1>%s</h1><p class="meta">필터맞춤 · %s 갱신</p>'%(e(g['title']),DATE)+g['body']+refs(g['refs'])+'<h2>다른 가이드</h2><ul>'+others+'</ul><p class="cta"><a href="/">내 공기청정기 필터 코드 찾기 →</a></p>'
    open(OUT+path,'w').write(art(path,g['title']+' — 필터맞춤',g['desc'],'<div class="crumb"><a href="/">홈</a> › <a href="/guide/">가이드</a></div>',inner))
gi='<h1>필터 가이드</h1><p>필터를 사고 관리할 때 자주 헷갈리는 내용을 제조사 고객지원 안내를 근거로 정리했습니다.</p><ul class="glist">'+''.join('<li><a href="/guide/%s.html">%s</a><p>%s</p></li>'%(g['slug'],e(g['title']),e(g['desc'])) for g in GUIDES)+'</ul>'
open(OUT+'/guide/index.html','w').write(art('/guide/','필터 가이드 — 필터맞춤','공기청정기 필터 교체 주기, 헤파필터 등급, 정품과 호환 필터, 세척 필터 구분법, 필터 리셋 방법, 다이슨 필터 고르기, 정수기 필터 종류와 교체 주기 정리.','<div class="crumb"><a href="/">홈</a> › 가이드</div>',gi))
open(OUT+'/about.html','w').write(art('/about.html','필터맞춤 소개','필터맞춤이 필터 데이터를 모으고 확인하는 방법, 운영 원칙과 정정 요청 방법.','',ABOUT))
urls=['/']+['/brand/%s.html'%s for s,*_ in BR]+['/water.html','/guide/']+['/guide/%s.html'%g['slug'] for g in GUIDES]+['/about.html','/privacy.html']
open(OUT+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('<url><loc>%s%s</loc><lastmod>%s</lastmod></url>\n'%(SITE,u,DATE) for u in urls)+'</urlset>\n')
open(OUT+'/robots.txt','w').write('User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n'%SITE)
print('ok',len(D),cnt)
