"""Correct four Book T paintings whose hands or layout were wrong as well as the count, by script.

  python scripts/fix_book_t_hands.py --out DIR [--only wands-10,cups-07]

The companion of fix_book_t_counts.py, for the cards where adding an object was not enough. No image model
is asked for anything: every part is cut from a painting already in the deck. Writes local PNGs only.

  wands-08  eight crossed four and four, held by four hands "clasped in two pairs": painted with six, and
            hands that gripped separately. The clasped pair, its fire and clouds come from the Six of Wands.
  wands-09  the same eight, and one upright in the fifth hand: painted with six and one, hands beside them.
  wands-10  the same eight, and two upright in the fifth hand: painted with four and two.
  cups-07   "two descending triangles above a point", a lotus over every cup but the lowest, the stems rising
            from that cup: rebuilt from the painting's own cup, flower, hand and sky. The stems are drawn here.
"""
import argparse
import os

from scipy.interpolate import CubicSpline
from scipy.ndimage import binary_dilation

from fix_book_t_counts import (Image, Wand, binary_closing, cut, fetch, flip_x, gaussian_filter, label,
                               map_coordinates, np, over, polygon)

SRC = {
    'wands-06': 'https://pub-71ebbc217e6247ecacb85126a6616699.r2.dev/flow-image-gen/1797572079770-3qxttfwkckd.png',
    'wands-08': 'https://pub-71ebbc217e6247ecacb85126a6616699.r2.dev/grammars/1797580336887-qy75uqfh9g9.png',
    'wands-09': 'https://pub-71ebbc217e6247ecacb85126a6616699.r2.dev/flow-image-gen/1797572132582-7tktbjynyfc.png',
    'wands-10': 'https://pub-71ebbc217e6247ecacb85126a6616699.r2.dev/grammars/1797580340039-3b2l7japr7d.png',
    'cups-07': 'https://pub-71ebbc217e6247ecacb85126a6616699.r2.dev/flow-image-gen/1797571943070-rfji401d3x.png',
}


def load(card):
    return fetch(SRC[card])


ARMS=[(65,545),(75,538.5),(86,543),(102.5,543),(112,549.5),(127,548.5),(137,554),(150,554.5),(161,556),(169,563.5),(200,570.5),(225,573),(250,578),(267,578.5),(282,576),(295,576.5),(301,582.5),(342,583.5),
(350,582.5),(375,573),(400,562.7),(427.5,564.3),(444,559.3),(455,561.5),(480,570.6),(495,577),(506,583.7),(520,584.4),(552,580),(560,577),(580,579),(590,577),(630,571),(652,569.5),(680,563.7),(687,556),(697,555),(707,557),(717,547.5),(735,548.7),(745,542.5),(757,542),(777,533.7),(785,544),
(769,570),(775,595),(796,610),(792,622),(752,632),(742,650),(746,665),(731,680),(737,694),
(702,692.5),(680,689.5),(650,684),(620,676.5),(600,672),(575,672.5),(565,665),(520,659.7),
(517.5,662),(519,671),(515,678),(509,680),(498,676.5),(497,684),(492.5,690),(486,692),(475.6,689.5),(473.7,696),(466,701.5),(456,702.7),(450,709),(440,711),(426,707),(417.5,712.5),(408.7,714.5),(398.7,710.7),(392.5,705.7),(382.5,704.5),(375,697),(366,697),(357.5,693),(352.5,685),(353.7,675.6),(346,679.5),(337.5,680.6),(330,675),(329,660),(285,662),(277,672),(250,672),(212,681),(182,685),(150,692),(110,694),
(110,690),(100,676),(85,677),(89,665),(85,652),(80,635),(52,625),(50,611),(75,597),(80,575)]
CL=[(-60,460),(0,460),(25,457),(45,463),(52,470),(44,425),(50,412),(48,400),(60,386),(75,391),(92,381),(110,388),(122,402),(124,418),(117,432),(125,445),(124,468),(145,467),(162,478),(170,493),(169,508),(185,508),(198,518),(200,535),(198,545),(210,550),(217,563),(217,578),(205,620),(208,680),(216,692),(216,704),(207,714),(205,722),(197,727),(203,742),(200,760),(190,774),(172,775),(173,792),(160,815),(140,826),(125,828),(100,822),(88,816),(70,819),(50,803),(30,795),(22,780),(20,765),(8,750),(0,745),(-60,745)]
CR=[(910,455),(848,455),(825,457),(815,430),(810,413),(790,411),(770,417),(757,432),(750,418),(735,418),(728,440),(717,447),(715,458),(698,462),(694,480),(698,490),(688,502),(665,505),(650,520),(648,545),(633,552),(628,572),(640,620),(637,683),(630,700),(640,712),(641,728),(650,728),(643,745),(645,762),(660,776),(678,776),(676,795),(690,818),(710,827),(722,829),(750,816),(765,816),(790,820),(805,815),(830,790),(838,760),(848,745),(910,745)]
CLF=[(-60,460),(0,460),(25,457),(45,463),(57,475),(60,487),(72,500),(78,522),(75,538),(68,545),(100,600),(205,620),(208,680)]+CL[CL.index((216,692)):]
CRF=[(910,455),(848,455),(825,457),(805,467),(795,480),(779,500),(777,520),(783,545),(740,600),(640,620),(637,683)]+CR[CR.index((630,700)):]
def pairsprite(CL=CL,CR=CR):
    img=load('wands-06'); sh=img.shape[:2]
    Y,X=np.mgrid[:sh[0],:sh[1]].astype(float)
    arms=polygon(sh,ARMS)
    cl=np.maximum(polygon(sh,CL),polygon(sh,CR))
    sky=(gaussian_filter(img[...,2]-img[...,0],1)>12)&(gaussian_filter((cl<.5).astype(float),6)>.02)
    lab,_=label((sky&(cl>0))|(cl<.5)); cl=cl*(1-gaussian_filter((lab==lab[100,424]).astype(float)*(cl>.5),.6)); cl=np.clip(cl,0,1)
    fire=(img[...,0]-img[...,2]>100)&(img[...,0]>115)&(np.hypot(X-424,Y-640)<240)&(np.abs(X-424)<185)
    wood=np.zeros(sh)
    fire=binary_closing(fire,iterations=2)
    # the wood of the wands that burned there is not fire
    for tx,ty in ((85,235),(203,138),(645,138),(765,235),(112,985),(198,1100),(738,985),(651,1100)):
        ux,uy=424-tx,640-ty; n=np.hypot(ux,uy); off=np.abs((X-tx)*uy-(Y-ty)*ux)/n
        fire&=~((off<24)&(np.hypot(X-424,Y-640)>128)&(gaussian_filter(img[...,0],1)<222)&((X-424)*(tx-424)>0)&((Y-640)*(ty-640)>0))
    lab,_=label(fire); fire=(np.bincount(lab.ravel())[lab]>25)&(lab>0)
    fire=gaussian_filter(fire.astype(float),.5)
    return img,arms,cl,fire
def place(out,S,cx,cy,k,ramp,what):
    """The pair of arms, hands at (cx, cy) and scale k; the sleeves stretch so the clouds reach the border."""
    img,arms,cl,fire=S
    h,w=out.shape[:2]
    Y,X=np.mgrid[:h,:w].astype(float)
    x=424+np.where(X<cx,-1,1)*np.where(np.abs(X-cx)<150*k,np.abs(X-cx)/k,
        150+(np.abs(X-cx)-150*k)*274/(np.where(X<cx,cx,w-1-cx)-150*k))
    y=(Y-cy)/k+640
    a={'fire':fire,'cloud':np.maximum(cl,arms),'bank':cl,'arms':arms}[what]
    if what=='fire': x=(X-cx)/k+424
    al=map_coordinates(a,[y,np.clip(x,0,847)],order=1,mode='constant')
    col=np.stack([map_coordinates(img[...,c],[y,x],order=3,mode='nearest') for c in range(3)],-1)
    if what!='fire':
        ar=map_coordinates(arms,[y,x],order=1,mode='constant')[...,None]
        lum=col.mean(-1)[...,None]
        col=(lum*ramp[0]+ramp[1])*(1-ar)+(lum*.7+col*.3)*np.array([1.01,.985,.925])*ar
    return over(out,(col,al))
def ramp(img,S,box):
    """Colours of this card's own clouds, as a straight line over the lightness of the borrowed ones."""
    p=img[box[1]:box[3],box[0]:box[2]].reshape(-1,3); l=p.mean(-1)
    q=S[0][620:800,0:150].mean(-1)
    A=np.stack([l,np.ones_like(l)],1); m=np.linalg.lstsq(A,p,rcond=None)[0]
    k=l.std()/q.std(); k=min(k,1.1); return m[0]*k, m[1]+m[0]*(l.mean()-k*q.mean())
def grain(img,box,seed=1):
    x0,y0,x1,y1=box; p=(img-np.stack([gaussian_filter(img[...,c],3) for c in range(3)],-1))[y0:y1,x0:x1]
    n=gaussian_filter(np.random.default_rng(seed).standard_normal(img.shape[:2]),.7)
    return (n/n.std()*p.mean(-1).std())[...,None]*.6
def rod(out,w,tip,to,reach,mirror=False,front=0.0):
    tip,to=np.array(tip,float),np.array(to,float)
    u=(to-tip)/np.hypot(*(to-tip))
    col,al=w.draw(out.shape[:2],tip,tip+u*reach,mirror)
    return over(out,(col,al),front)
def w08_():
    img=load('wands-08'); sh=img.shape[:2]; Y,X=np.mgrid[:sh[0],:sh[1]].astype(float)
    C=(413,620)
    E=((18,18),(18,18))
    H={k:Wand(img,t,i,u,e) for k,(t,i,u,e) in dict(
      tl1=((90,255),(238,425),215,((16,16),(17,14))), tl2=((104,188),(268,425),270,((17,17),(13,13))), tl3=((160,172),(305,410),270,((17,17),(15,14))),
      tr1=((733,253),(590,425),215,((16,16),(14,17))), tr2=((722,192),(560,425),270,((17,17),(13,13))), tr3=((671,173),(522,410),270,((17,17),(14,15))),
      bl1=((74,975),(290,740),310,((17,17),(13,13))), bl2=((100,1028),(292,770),300,((17,17),(13,13))), bl3=((148,1032),(300,790),270,((17,17),(13,13))),
      br1=((748,975),(540,740),310,((17,17),(13,13))), br2=((722,1028),(533,770),300,((17,17),(13,13))), br3=((672,1032),(524,790),270,((17,17),(13,13)))).items()}
    return img,H

def w08():
    img,H=w08_()
    sh=img.shape[:2]; Y,X=np.mgrid[:sh[0],:sh[1]].astype(float)
    # clear the old middle: hands, crossing and its fire
    old=polygon(sh,[(215,420),(300,395),(372,440),(372,385),(385,365),(450,365),(466,385),(466,440),(520,395),(610,420),(690,560),(690,720),(600,790),(520,812),(440,790),(390,800),(300,812),(230,790),(130,720),(130,560)])
    old=gaussian_filter(old,2)
    light=gaussian_filter(img.mean(-1),2)
    r=np.hypot(X-413,Y-620)
    glow=np.stack([np.interp(r,[0,150,260,400],v) for v in ([252,246,232,214],[232,216,188,140],[168,138,92,60])],-1)
    g=grain(img,(290,300,340,350))
    out=over(img,(glow+g,old))
    C=np.array([413,620.])
    a=[('tl1',None,0),('tl2',None,0),('tl3',None,0),('tl3',(222,150),1),('br1',None,0),('br2',None,0),('br3',None,0),('br3',(606,1058),1)]
    b=[('tr1',None,0),('tr2',None,0),('tr3',None,0),('tr3',(604,150),1),('bl1',None,0),('bl2',None,0),('bl3',None,0),('bl3',(218,1058),1)]
    for grp in (a,b):
        for k,t,m in sorted(grp,key=lambda q:-q[2]):
            w=H[k]; tip=w.tip if t is None else np.array(t,float)
            to=C if t is not None else w.tip+w.u*600
            out=rod(out,w,tip,to,np.hypot(*(C-tip))+6,bool(m))
    return out

def rodcut(out,img,src,dst,pts,mirror,front,stop):
    """Copy a rod; `stop` = y range beyond which the hands hide it."""
    col,al=cut(img,src,dst,pts,mirror=mirror)
    Y=np.mgrid[:out.shape[0],:out.shape[1]][0]
    al=al*((Y<stop[1])&(Y>stop[0]))
    return over(out,(col,al),front)
def w09():
    img=load('wands-09'); sh=img.shape[:2]; Y,X=np.mgrid[:sh[0],:sh[1]].astype(float)
    L=[(40,520),(150,545),(185,532),(230,536),(285,560),(300,620),(290,690),(240,715),(150,715),(60,740)]
    old=gaussian_filter(np.maximum(polygon(sh,L),polygon(sh,flip_x(L,848))),2)
    r=np.hypot(X-424,(Y-620))
    glow=np.stack([np.interp(r,[0,140,220,400],v) for v in ([250,246,238,205],[225,215,196,150],[150,135,112,80])],-1)
    o=over(img,(glow+grain(img,(300,330,330,380)),old))
    # the inner wand of each three, outlined, is copied once more inside it
    tl=[(212,254),(227,260),(238,285),(262,325),(284,360),(300,368),(303,382),(322,422),(372,500),(352,520),(300,432),(276,400),(272,385),(244,335),(222,305),(202,282),(196,268),(201,257)]
    o=rodcut(o,img,((212,262),(372,520)),((272,212),(396,500)),tl,False,0,(0,500))
    o=rodcut(o,img,((212,262),(372,520)),((576,212),(452,500)),tl,True,0,(0,500))
    bl=[(198,994),(184,988),(183,972),(200,945),(238,905),(242,885),(262,862),(322,780),(352,735),(372,752),(338,800),(300,850),(262,912),(250,930),(215,985)]
    o=rodcut(o,img,((196,988),(362,742)),((268,1030),(396,742)),bl,False,0,(745,1264))
    o=rodcut(o,img,((196,988),(362,742)),((580,1030),(452,742)),bl,True,0,(745,1264))
    return img,o
def w10(S,r):
    img=load('wands-10'); sh=img.shape[:2]; Y,X=np.mgrid[:sh[0],:sh[1]].astype(float)
    def quad(a,b,hw):
        a,b=np.array(a,float),np.array(b,float); u=(b-a)/np.hypot(*(b-a)); v=np.array([-u[1],u[0]])*hw
        return polygon(sh,[tuple(a-v),tuple(b-v),tuple(b+v),tuple(a+v)])
    rods=[((174,173),(503,620),15),((234,136),(345,330),15),((604,124),(478,345),15),((664,172),(395,560),15),((353,216),(385,860),19),((480,210),(415,860),19),
          ((123,925),(330,600),16),((212,930),(330,690),16),((607,925),(520,700),16),((693,887),(540,690),16)]
    rod_=np.max([quad(*q) for q in rods],0)
    L1=[(0,225),(60,265),(165,345),(165,372),(310,380),(330,352),(412,352),(412,450),(380,465),(160,465),(130,600),(0,600)]
    L2=[(0,520),(70,595),(140,635),(260,628),(310,595),(395,605),(390,690),(330,698),(150,735),(90,790),(40,830),(0,820)]
    R1=[(826,300),(740,375),(690,400),(540,415),(500,365),(420,365),(420,465),(545,480),(690,510),(740,600),(826,620)]
    R2=[(826,570),(735,625),(590,640),(500,605),(448,625),(455,690),(500,708),(600,700),(700,745),(760,820),(826,800)]
    old=np.max([polygon(sh,p) for p in (L1,L2,R1,R2)],0)
    white=gaussian_filter(((img.min(-1)>165)&(old>.5)).astype(float),2.5)>.12
    rod_=rod_*(1-gaussian_filter(white.astype(float),.6))
    bad=gaussian_filter(np.maximum(old,rod_),2)>.02
    v=(~bad&(img.mean(-1)>35)).astype(float); num=den=0
    for kk,wt in ((1,1),(2,1e-2),(5,1e-4)):
        den=den+wt*gaussian_filter(v,16*kk); num=num+wt*np.stack([gaussian_filter(img[...,c]*v,16*kk) for c in range(3)],-1)
    o=over(img,(num/(den[...,None]+1e-12)+grain(img,(300,720,330,750)),gaussian_filter(old,2)*(1-rod_)))
    o=place(o,S,412,702,.84,r,'bank'); o=place(o,S,412,413,.84,r,'bank'); o=place(o,S,412,652,.84,r,'bank')
    o=over(o,(img,rod_*(1-old*(np.abs(X-412)>130))))
    # the same wood again: half rods with their caps, from the four longest stretches in the painting
    def shape(a,b,cap,w):
        a,b=np.array(a,float),np.array(b,float); u=(b-a)/np.hypot(*(b-a)); v=np.array([-u[1],u[0]]); n=np.hypot(*(b-a))
        pr=[(-1,-9),(3,-cap+2),(8,-cap),(20,-cap),(30,-w-2),(36,-w),(n,-w),(n,w),(36,w),(30,w+2),(20,cap),(8,cap),(3,cap-2),(-1,9)]
        return [tuple(a+u*d+v*c) for d,c in pr]
    T=((171,172),(322,398)); Tp=shape(*T,20,15.5)
    B=((125,927),(282,692)); Bp=shape(*B,20,15)
    C=(412,540)
    def add(o,src,p,tip,m):
        t=np.array(tip,float); u=(np.array(C)-t)/np.hypot(*(np.array(C)-t)); n=np.hypot(*(np.array(src[1])-np.array(src[0])))
        front=rod_*front0
        return rodcut(o,img,src,(tuple(t),tuple(t+u*n)),p,m,front,(0,1264))
    front0=0.0  # the four painted diagonals first, whole again where the old hands were; then the new ones behind them
    def ex(tip,to): 
        t=np.array(tip,float); return t,(np.array(to,float)-t)/np.hypot(*(np.array(to,float)-t))
    front0=1.0
    for tip,m in (((120,238),False),((280,92),False),((706,238),True),((553,92),True)): o=add(o,T,Tp,tip,m)
    for tip,m in (((72,868),False),((284,968),False),((754,868),True),((542,968),True)): o=add(o,B,Bp,tip,m)
    # the second upright comes out below the fist beside the first
    low=[(387,903),(423,903),(420,1044),(423,1050),(420,1078),(408,1081),(392,1078),(389,1048),(392,1042)]
    o=rodcut(o,img,((405,900),(406,1076)),((428,896),(437,1058)),low,True,polygon(sh,[(380,880),(421,880),(421,903),(417,1044),(420,1050),(417,1076),(408,1079),(394,1075),(392,1048)]),(908,1264))
    o=over(o,(np.zeros_like(o)+np.array([38,26,20.]),gaussian_filter(polygon(sh,[(419,903),(432,908),(447,905),(448,909),(432,913),(418,910)]),.4)))
    return img,o

def two(o, cx, y1, y2, r, S, F):
    for what, cy, sprite in (('fire', y1, S), ('fire', y2, S), ('cloud', y1, F), ('cloud', y2, S)):
        o = place(o, sprite, cx, cy, .84, r, what)
    return o


def wands_08():
    S, F = pairsprite(), pairsprite(CLF, CRF)
    return two(w08(), 413, 497, 742, ramp(load('wands-08'), S, (0, 640, 120, 840)), S, F)


def wands_09():
    S, F = pairsprite(), pairsprite(CLF, CRF)
    img, o = w09()
    return two(o, 424, 500, 742, ramp(img, S, (0, 760, 90, 900)), S, F)


def wands_10():
    S = pairsprite()
    r = ramp(load('wands-10'), S, (0, 150, 60, 230))
    _, o = w10(S, r)
    for what in ('fire', 'arms'):
        for cy in (413, 652):
            o = place(o, S, 412, cy, .84, r, what)
    return o

def cups_07():
    img=load('cups-07'); sh=img.shape[:2]; Y,X=np.mgrid[:sh[0],:sh[1]].astype(float)
    CUP=[(-64,13),(-61,6),(-45,1),(-20,-2),(0,-3),(20,-2),(45,1),(61,6),(65,13),(63,21),(56,33),(52,55),(50,70),(45,84),(33,97),(14,108),(14,113),(17,118),(17,124),(11,132),(12,150),(18,166),(28,179),(41,187),(45,195),(40,201),(20,206),(0,207),(-20,206),(-40,201),(-45,195),(-41,187),(-28,179),(-18,166),(-12,150),(-11,132),(-16,124),(-16,118),(-14,113),(-14,108),(-33,97),(-45,84),(-50,70),(-53,55),(-56,33),(-62,21)]
    cup=[(725+x*.985,164+y*.99) for x,y in CUP]
    Fl=[(516,424),(515,437),(508,443),(504,455),(494,464),(480,471),(470,484),(463,505),(457,528),(461,534),(482,528),(486,535),(489,554),(494,552),(502,546),(507,560),(511,557),(518,550),(526,558),(533,565),(538,560),(545,545),(560,557),(564,553),(568,542),(578,547),(582,543),(579,518),(590,523),(601,526),(605,523),(598,508),(590,486),(582,472),(566,462),(548,454),(542,442),(535,435),(527,432),(525,424)]
    # 1. an empty sky: every cup, flower, stem and leaf, and the two clouds they crossed, are cleared
    obj=np.zeros(sh)
    for cx,ty,k in ((129,163,1),(275,163,1),(580,163,1),(725,163,1),(201,385,1),(653,385,1),(597,897,1.13)):
        obj=np.maximum(obj,polygon(sh,[(cx-74*k,ty-9*k),(cx+74*k,ty-9*k),(cx+74*k,ty+30*k),(cx+62*k,ty+90*k),(cx+30*k,ty+118*k),(cx+30*k,ty+150*k),(cx+56*k,ty+180*k),(cx+58*k,ty+216*k),(cx-58*k,ty+216*k),(cx-56*k,ty+180*k),(cx-30*k,ty+150*k),(cx-30*k,ty+118*k),(cx-62*k,ty+90*k),(cx-74*k,ty+30*k)]))
    for p in ([(0,350),(50,352),(90,400),(150,450),(300,520),(300,550),(0,552)],[(848,410),(800,420),(730,470),(725,560),(495,625),(495,660),(848,665)],
              [(115,620),(330,620),(330,780),(115,780)],[(300,350),(420,350),(420,460),(300,460)],[(425,230),(550,230),(550,350),(425,350)],[(455,425),(610,425),(610,570),(455,570)],[(585,655),(735,655),(735,815),(585,815)],[(285,605),(350,605),(350,705),(285,705)],[(225,600),(255,600),(255,640),(225,640)]):
        obj=np.maximum(obj,polygon(sh,p))
    zone=((Y<868)|((Y<890)&(X<400)&(X>330)&(Y<887-(X-374)*.5)))&(X>240)&(X<620)&~((X>465)&(Y<128))
    ink=(gaussian_filter(img,(.8,.8,0)).mean(-1)<150)&zone&~((Y<128))|((Y>=128)&(Y<150)&zone&(img.mean(-1)<140))
    obj=np.maximum(obj,binary_dilation(ink,iterations=7).astype(float)*zone)
    cloudbank=polygon(sh,[(0,780),(70,800),(120,860),(120,870),(230,880),(280,1000),(848,1264),(0,1264)])
    stemlow=polygon(sh,[(385,985),(405,975),(470,985),(490,1090),(480,1160),(450,1185),(425,1170),(395,1140),(385,1090)])
    keep=polygon(sh,[(470,118),(480,104),(560,80),(620,60),(700,40),(730,0),(848,0),(848,150),(760,146),(680,136),(600,128),(480,128)])
    obj=obj*(1-keep)
    v=((gaussian_filter(np.maximum(obj,0),3)<.02)&(keep<.02)&(cloudbank<.5)).astype(float)
    v*=1-polygon(sh,[(690,800),(848,800),(848,940),(690,940)]); v*=1-polygon(sh,[(270,1080),(340,860),(500,850),(500,1190),(300,1200)])
    num=den=0
    for k,w in ((1,1),(2.5,1e-3),(6,1e-7)):
        den=den+w*gaussian_filter(v,14*k); num=num+w*np.stack([gaussian_filter(img[...,c]*v,14*k) for c in range(3)],-1)
    base=num/(den[...,None]+1e-15)
    p=(img-np.stack([gaussian_filter(img[...,c],3) for c in range(3)],-1))[20:120,300:440]
    rng=np.random.default_rng(2); n=gaussian_filter(rng.standard_normal(sh),.7); base+= (n/n.std()*p.mean(-1).std())[...,None]
    n=gaussian_filter(rng.standard_normal(sh),(9,26)); base+=(n/n.std()*2.2)[...,None]*np.array([1,.9,-.6])
    out=over(img,(base,gaussian_filter(obj,2.2)))
    # 2. clouds again, both from the clear one at the top right
    cl=[(692,919),(699,911),(719,906),(732,902),(736,893),(750,881),(763,877),(767,871),(780,870),(792,871),(795,864),(793,846),(801,828),(816,815),(835,812),(856,816),(856,931),(840,930),(820,931),(800,928),(770,925),(740,923),(710,924),(697,922)]
    def put(out,dx,dy,mirror,k=1.0):
        x=((847-X) if mirror else X); x=(x-847)/k+847-(0 if not mirror else 0); y=(Y-dy)/k+815
        col=np.stack([map_coordinates(img[...,c],[y,x],order=3,mode='nearest') for c in range(3)],-1)
        al=map_coordinates(polygon(sh,cl),[y,x],order=1); return over(out,(col,gaussian_filter(al,.4)))
    out=put(out,0,395,True,1.35); out=put(out,0,585,False,1.15)
    # 3. stems: one tube per flower, drawn with the ink line and the olive of the painted ones
    def stem(out,pts,w=6.2):
        pts=np.array(pts,float); t=np.r_[0,np.cumsum(np.hypot(*np.diff(pts,axis=0).T))]; cs=CubicSpline(t,pts); u=np.linspace(0,t[-1],1400); c=cs(u); d=cs(u,1); d/=np.hypot(*d.T)[:,None]; nn=np.stack([-d[:,1],d[:,0]],1)
        def tube(a,b): return polygon(sh,[tuple(p) for p in np.r_[c+nn*a,(c+nn*b)[::-1]]])
        def ln(a,wd,z=None): return tube(a-wd/2,a+wd/2)
        def rgb(v): return np.zeros_like(out)+np.array(v,float)
        g=gaussian_filter(rng.standard_normal(sh),.7)*16
        out=over(out,(rgb((52,42,26)),gaussian_filter(tube(-w-.3,w+.3),.45)))
        out=over(out,(rgb((150,140,90))+g[...,None],gaussian_filter(tube(-w+2.1,w-2.1),.45)))
        out=over(out,(rgb((186,175,122))+g[...,None],gaussian_filter(tube(-1.2,1.6),.6)*.8))
        out=over(out,(rgb((92,82,48)),gaussian_filter(ln(-2.6,1.0),.4)*.75))
        return out
    AX=(190,658); M=424
    def side(p,right): return [(848-x,y) for x,y in p] if right else p
    S=dict(
     a=[(432,905),(414,845),(398,760),(385,640),(390,520),(394,400),(384,250),(352,120),(290,50),(225,38),(194,62),(190,92)],
     e=[(422,905),(398,845),(360,760),(330,650),(312,540),(288,440),(246,390),(206,388),(191,412),(190,432)],
     c=[(440,905),(448,845),(466,760),(476,640),(474,520),(478,400),(486,290),(474,210),(446,186),(427,200),(424,226)],
     d=[(428,905),(424,850),(394,780),(374,690),(374,600),(386,538),(408,520),(423,534),(424,556)])
    for p in (S['a'],side(S['a'],1),S['c'],S['d'],S['e'],side(S['e'],1)): out=stem(out,p)
    # 4. flowers and cups: 2, 1, 2, 1, then the point
    def flower(out,x,y,k,m): return over(out,cut(img,((520,428),(531,560)),((x,y),(x,y+132*k)),Fl,mirror=m))
    def cupat(out,x,y,k): return over(out,cut(img,((725,163),(725,370)),((x,y),(x,y+207*k)),cup))
    k=.76; f=.74
    cups=[(190,182),(658,182),(424,316),(190,522),(658,522),(424,646)]
    for x,y in cups:
        out=flower(out,x,y-100,f,x>424); out=cupat(out,x,y+6,k)
    # 5. hand in front of the stems; below it the stems rise from the lowest cup
    hand=[(374,887),(385,882),(408,873),(432,873),(455,866),(470,862),(481,875),(480,895),(486,915),(482,935),(484,950),(478,965),(470,985),(450,993),(425,985),(405,985),(402,1010),(360,1030),(330,1000),(330,950)]
    tops=polygon(sh,hand)
    out=over(out,(img,gaussian_filter(tops,.5)))
    low=(428,1078); kk=.86
    lowcup=cut(img,((725,163),(725,370)),(low,(low[0],low[1]+207*kk)),cup)
    # the painted stems, kept only as far as the cup's mouth
    mouth=polygon(sh,[(low[0]+52*kk*np.cos(a),low[1]+12*kk+(7.5*kk)*np.sin(a)) for a in np.linspace(0,2*np.pi,60)])
    above=(Y<low[1]+12*kk).astype(float)
    st=((img.mean(-1)<165)&(stemlow>.5)).astype(float)
    green=binary_closing(((img[...,0]-img[...,2]>38)&(img.mean(-1)<178)|(img.mean(-1)<95))&(stemlow>.5),iterations=2)
    lab,_=label(green); green=(np.bincount(lab.ravel())[lab]>800)&(lab>0)
    sm=gaussian_filter(green.astype(float),.5)
    # clear them below the mouth and beside the cup
    v2=((gaussian_filter(binary_dilation(green,iterations=5).astype(float),2)<.02)&(img.mean(-1)>150)).astype(float)
    num=den=0
    for q,w in ((1,1),(2.5,1e-3)):
        den=den+w*gaussian_filter(v2,9*q); num=num+w*np.stack([gaussian_filter(img[...,c]*v2,9*q) for c in range(3)],-1)
    wipe=gaussian_filter((binary_dilation(green,iterations=4)&(Y>1000)).astype(float),1)
    out=over(out,(num/(den[...,None]+1e-12)+(n*0)[...,None],wipe*(1-tops)))
    out=over(out,lowcup)
    # stems drawn together into the mouth
    for dx,x0 in ((-30,413),(-17,416),(-6,424),(6,432),(18,440),(30,449)):
        tmp=stem(out,[(x0,975),(x0+(dx-(x0-428))*.3,1010),(low[0]+dx*.95,1060),(low[0]+dx,1100)],5.4)
        ok=np.maximum(mouth,((Y<low[1]+4)).astype(float))*(Y>980)
        out=over(out,(tmp,ok))
    out=over(out,(img,gaussian_filter(tops,.5)))
    return out


CARDS = {'wands-08': wands_08, 'wands-09': wands_09, 'wands-10': wands_10, 'cups-07': cups_07}


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--out', required=True)
    p.add_argument('--only', default='')
    a = p.parse_args()
    os.makedirs(a.out, exist_ok=True)
    for c in (a.only.split(',') if a.only else CARDS):
        f = os.path.join(a.out, c + '-painting-counted.png')
        Image.fromarray(CARDS[c]().round().clip(0, 255).astype('uint8')).save(f)
        print(f)


if __name__ == '__main__':
    main()
