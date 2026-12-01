from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor, Color, white
from reportlab.lib.pagesizes import A4
from pypdf import PdfReader

ROOT=Path('/Users/seonghyeonkim/WorkingSpace/KSNVE/ksnve-conference')
OUT=ROOT/'output/pdf/ksnve_app_operation_report_202611.pdf'
pdfmetrics.registerFont(TTFont('KR','/System/Library/Fonts/Supplemental/AppleGothic.ttf'))
W,H=A4
c=canvas.Canvas(str(OUT),pagesize=A4)
c.setTitle('2026 추계학술대회 앱 운영 결과 보고서')
c.setAuthor('KSNVE')
ink='#172B43';muted='#607287';line='#DEE6ED';light='#F3F6F9'
phase=['#7792AD','#087F8C','#D49A36']
def rect(x,y,w,h,color,r=0):
 c.setFillColor(HexColor(color));c.setStrokeColor(HexColor(color))
 if r:c.roundRect(x,y,w,h,r,fill=1,stroke=0)
 else:c.rect(x,y,w,h,fill=1,stroke=0)
def text(x,y,s,size=9,color=ink,font='KR',align='left'):
 c.setFillColor(HexColor(color));c.setFont(font,size)
 {'left':c.drawString,'center':c.drawCentredString,'right':c.drawRightString}[align](x,y,str(s))
def rule(x1,y,x2,color=line):
 c.setStrokeColor(HexColor(color));c.setLineWidth(.5);c.line(x1,y,x2,y)
def title(x,y,n,s,sub):
 text(x,y,n,9,'#087F8C','Helvetica-Bold');text(x+19,y,s,11)
 text(x,y-16,sub,8,muted)
def axis(x,y,w,maxv,ticks):
 for v in ticks:
  xx=x+w*v/maxv
  text(xx,y-10,str(v),7,muted,'Helvetica',align='center')
 rule(x,y,x+w)

rect(0,H-9,W,9,ink)
text(30,806,'2026 추계학술대회 앱 운영 결과 보고서',20)
text(30,786,'ksnve.org  |  Google Analytics 4 이용 분석  |  조회일 2026.12.01',9,muted)
cards=[('15.1배','행사 중 하루 평균 방문 증가'),('77.9%','행사 중 휴대폰 사용자 비중'),('62.1%','11월 조회 중 행사 3일의 비중')]
for i,(value,label) in enumerate(cards):
 x=30+i*181
 rect(x,713,173,57,light,6)
 text(x+12,741,value,23,'#087F8C','KR')
 text(x+12,724,label,8.5,muted)
text(30,695,'비교 기간',9)
for x,s,col in [(92,'행사 전 11.1-24 (24일)',phase[0]),(260,'행사 중 11.25-27 (3일)',phase[1]),(428,'종료 후 11.28-30 (3일)',phase[2])]:
 rect(x,695,6,6,col);text(x+10,695,s,8)

cols=[30,235,345,455,565]
rect(30,652,535,25,ink)
for x,s in [(42,'기간별 이용 현황'),(290,'행사 전'),(400,'행사 중'),(510,'종료 후')]:
 text(x,661,s,9,'#FFFFFF',align='left' if x==42 else 'center')
rows=[('총 사용자¹ / 활성 사용자','378 / 378명','380 / 375명','91 / 71명'),
 ('방문 횟수 (세션)','887회','1,674회','120회'),
 ('페이지 조회수','7,008회','12,161회','408회'),
 ('참여 세션 비율','64.15%','71.51%','55.00%'),
 ('방문당 평균 참여 시간','2분 5초','2분 18초','1분')]
for i,row in enumerate(rows):
 y=652-(i+1)*20
 if i%2==0:rect(30,y,535,20,light)
 text(42,y+6,row[0],9)
 for x,s in zip([290,400,510],row[1:]):text(x,y+6,s,9,align='center')
rule(30,552,565)

# 01: daily total users, Wednesday to Friday only.
title(30,531,'01','행사 일자별 총 사용자','당일 중복 제거 사용자 수 · 토요일 제외')
bx=62;by=399;bw=208;bh=94
for tick in [0,100,200,300]:
 yy=by+bh*tick/300
 rule(bx,yy,bx+bw,'#E8EDF1');text(bx-6,yy-2,str(tick),7,muted,'Helvetica',align='right')
for i,(label,val) in enumerate([('11.25 수',227),('11.26 목',244),('11.27 금',161)]):
 x=bx+15+i*68
 rect(x,by,36,bh*val/300,phase[1])
 text(x+18,by+bh*val/300+7,str(val)+'명',10,align='center')
 text(x+18,by-16,label,8,align='center')
text(30,367,'3일 전체 순사용자 380명 · 일별 수치는 합산 불가',8,muted)

# 02: comparable daily volumes; each panel starts at zero.
title(310,531,'02','기간 길이를 보정한 이용량','각 기간 누적값 ÷ 일수 · 그래프별 가로축 범위 상이')
for top,label,vals,mx in [(490,'하루 평균 방문 (회)',[887/24,558,40],600),(424,'하루 평균 페이지 조회 (회)',[292,12161/3,136],4500)]:
 text(310,top,label,8.5)
 for i,(name,val) in enumerate(zip(['전','중','후'],vals)):
  yy=top-16-i*13
  text(311,yy,name,8,muted)
  rect(329,yy-1,185*val/mx,7,phase[i])
  text(329+185*val/mx+5,yy,f'{val:,.1f}',8,ink,'Helvetica')
 rule(329,top-45,514)

# 03: device percentages are directly reported, never normalized.
title(30,342,'03','접속 디바이스','활성 사용자 기준 (%) · 휴대폰 / 컴퓨터')
device_colors=['#087F8C','#A6B7C8']
for x,col,label in [(30,device_colors[0],'휴대폰'),(103,device_colors[1],'컴퓨터')]:
 rect(x,310,7,7,col);text(x+11,310,label,8)
for i,(name,vals) in enumerate([('행사 전',[36.51,63.49]),('행사 중',[77.87,19.47]),('종료 후',[47.89,52.11])]):
 top=287-i*31
 text(30,top-4,name,8.5)
 for j,val in enumerate(vals):
  yy=top-j*11
  rect(77,yy-2,151*val/100,7,device_colors[j])
  text(77+151*val/100+4,yy-1,f'{val:.1f}',8,ink,'Helvetica')
axis(77,207,151,100,[0,50,100])
text(30,182,'태블릿: 행사 중 2.9% · 기기 간 사용자 중복 가능',8,muted)

# 04: page share comparison across unequal periods.
title(310,342,'04','주요 접속 페이지','전체 페이지 조회 대비 비중 (%) · 색상은 기간과 동일')
pagevals=[('홈',[2272/7008*100,4746/12161*100,147/408*100]),
 ('내 일정',[367/7008*100,1141/12161*100,23/408*100]),
 ('논문 목록',[611/7008*100,462/12161*100,28/408*100]),
 ('더보기',[508/7008*100,492/12161*100,21/408*100])]
for i,(name,vals) in enumerate(pagevals):
 top=303-i*27
 text(310,top-6,name,8)
 for j,val in enumerate(vals):
  yy=top-j*7
  rect(366,yy-2,147*val/45,4.5,phase[j])
  text(366+147*val/45+4,yy-2,f'{val:.1f}',7,ink,'Helvetica')
axis(366,198,147,45,[0,15,30,45])
text(310,174,'개별 논문·세션 상세 페이지는 별도 주소로 집계',8,muted)

rect(30,106,535,58,light,6)
text(42,147,'운영 평가',10,'#087F8C')
text(42,131,'행사 중에는 모바일과 내 일정의 반복 활용이 두드러졌다. 종료 후 하루 방문은 40회로',9)
text(42,117,'행사 전 수준으로 돌아왔으며, 다음 행사에서는 모바일 홈·내 일정의 사용성을 우선 관리한다.',9)
rule(30,94,565)
foot=[
 '자료: Google Analytics 4, 2026.11.1-30. 12월 1일 접속은 제외했으며 최근 집계는 추후 갱신될 수 있음.',
 '¹ 총 사용자는 신규 사용자 수가 아님. 기간·날짜 간 중복이 있어 합산할 수 없으며, 11월 전체 순사용자는 719명.',
 '일별 사용자 수는 수·목·금 각각 별도 조회. 디바이스 비중은 활성 사용자 기준이며 100%와 일치하지 않을 수 있음.',
 '하루 평균 비교는 기간 길이를 보정한 값임. 운영자 접속 및 종료 후 주말의 영향은 분리하지 않음.'
]
for i,s in enumerate(foot):text(30,80-i*12,s,7.5,muted)
c.showPage();c.save()
r=PdfReader(OUT)
assert len(r.pages)==1
txt=r.pages[0].extract_text()
assert '재방문' not in txt
for s in ['227명','244명','161명','380 / 375명','719명']:assert s in txt,s
print(OUT)
print('Verified 1 page and key data; returning-user metrics omitted.')
