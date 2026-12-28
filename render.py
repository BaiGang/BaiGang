import random,re,sys,urllib.request,os
from PIL import Image,ImageDraw,ImageFont
raw=open(sys.argv[1]).read() if len(sys.argv)>1 else urllib.request.urlopen('https://github.com/users/BaiGang/contributions',timeout=30).read().decode()
cells=sorted(re.findall(r'data-date="([\d-]+)"[^>]*data-level="(\d)"',raw))
assert 360<=len(cells)<=371 and len(dict(cells))==len(cells)
random.seed(8)
base=Image.new('RGB',(900,332))
d=ImageDraw.Draw(base)
def box(x,y,w,h,c):d.rectangle((x,y,x+w-1,y+h-1),fill=c)
for y in range(182):
 t=(y/182)**2
 box(0,y,900,1,(int(10+95*t),int(14+47*t),int(36+137*t)))
box(0,182,900,150,'#090f20')
for i in range(125):
 x=random.randrange(900); y=random.randrange(130)
 if x>350 or y<24:box(x,y,2,2,'#919acf')
for y in range(40,136,4):
 r=int((48**2-(y+2-88)**2)**.5)
 box(712-r,y,2*r,4 if y<88 else 3,(255,220-y,128))
for layer,c in enumerate(['#362c69','#191d40','#090f20']):
 x=0
 while x<900:
  w=random.randrange(12,37);y=random.randrange(94,156)+layer*13+(36 if x<360 else 0)
  box(x,y,w,182-y if y<182 else 1,c)
  for j in range(5):
   if y<165:box(x+random.randrange(w-4),random.randrange(y,171),3,2,'#6861ab')
  x+=w
# Beijing skyline
ink='#090f20'
d.polygon([(575,182),(568,59),(574,49),(612,42),(607,53),(584,61),(590,182)],ink)
d.polygon([(612,42),(636,55),(625,138),(579,147),(579,125),(609,119)],ink)
for y in range(64,119,6):box(619,y,6,2,'#6861ab')
box(791,66,3,90,ink)
for y,w in [(83,10),(100,24),(106,18),(111,12)]:box(792-w//2,y,w,6,ink)
def label(x,y,s,size,color):
 mac='/System/Library/Fonts/Menlo.ttc'
 font=ImageFont.truetype(mac,size,1) if os.path.exists(mac) else ImageFont.truetype('DejaVuSansMono-Bold.ttf',size)
 d.text((x,y),s,font=font,fill=color,anchor='lt')
label(28,36,'BaiGang',60,'#f4f6ff')
label(32,109,'BEIJING  /  UTC +08',16,'#71f7dc')
label(28,303,'GITHUB  //  CONTRIBUTIONS',13,'#98a9cf')
label(674,303,cells[0][0]+' — '+cells[-1][0],13,'#98a9cf')
import datetime
offset=(datetime.date.fromisoformat(cells[0][0]).weekday()+1)%7
levels={((i+offset)//7,(i+offset)%7):int(v) for i,(_,v) in enumerate(cells)}
path=[(x,y) for y in range(7) for x in (range(53) if y%2==0 else reversed(range(53)))]
def frame(n):
 global d
 im=base.copy();d=ImageDraw.Draw(im)
 for i,(x,y) in enumerate(path):
  k=n-i; X=28+x*16;Y=184+y*16
  color=['#19243b','#14616a','#199b91','#35d6ad','#97ffe2'][levels.get((x,y),0)]
  if k>0 and k<155:color='#19243b'
  if 0<=k<12:color=['#fff6cd','#ffba76','#ff876d','#fc638a','#db5799','#ae519e'][k//2]
  d.rounded_rectangle((X,Y,X+11,Y+11),2,color)
  if k==0:box(X+3,Y+3,2,3,ink);box(X+8,Y+3,2,3,ink)
 a=n%134
 if a<66:
  for j in range(12):
   x=536-3*a+3*j;y=8+a-j
   if y>0:box(x,y,4,2,'#eaffff' if j<3 else '#727db8')
 return im.quantize(128)
frame(0).save('night.gif',save_all=True,append_images=(frame(i) for i in range(2,402,2)),duration=80,loop=0)
