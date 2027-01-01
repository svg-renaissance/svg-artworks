"""SVG RENAISSANCE / A Celebration of Earth. Run directly with Python. No artwork input."""
from math import sin,cos,pi,exp,atan2,sqrt,hypot,radians,log
from random import Random
from pathlib import Path
import json
import numpy as np
from scipy.ndimage import map_coordinates
import contourpy
import shapely as shp
HERE=Path(__file__).resolve()
DATA=next(d/'data' for d in HERE.parents if (d/'data/Earth.json').exists())
SEED=2027
W,H=1920,1080
cx,cy,R=960,766,251
tau=2*pi
A=[]; D=[]
add=A.append
def f(x):return ('%.2f'%x).rstrip('0').rstrip('.') or '0'
def xy(x,y):return f(x)+' '+f(y)
def poly(q):return 'M'+' '.join(xy(*t) for t in q)
def ink(c):return 'url(#'+c[1:]+')' if c.startswith('@') else '#'+c
def path(d,c,a=1,sw=0,extra=''):
    if not d or a<.005:return
    s='stroke' if sw else 'fill'
    t=(f' fill="none" stroke-width="{f(sw)}"' if sw else '')
    if a<1:t+=f' {s}-opacity="{f(a)}"'
    add(f'<path d="{d}" {s}="{ink(c)}"{t}{extra}/>')
def group(name,attrs=''):add(f'<g id="{name}"{attrs}>')
def end():add('</g>')
def ellipse(x,y,u,v,c,a=1,theta=0):
    t=f' transform="rotate({f(theta)} {xy(x,y)})"' if theta else ''
    add(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(u)}" ry="{f(v)}" fill="{ink(c)}" fill-opacity="{f(a)}"{t}/>')
def grad(name,stops,direction='r'):
    typ='radialGradient' if direction.startswith('r') else 'linearGradient'
    attrs={'v':'x2="0" y2="1"','h':'x2="1" y2="0"'}.get(direction,direction[1:] if direction.startswith('r') else direction)
    stops=''.join(f'<stop offset="{k}" stop-color="#{c}" stop-opacity="{a}"/>' for k,c,a in stops)
    D.append(f'<{typ} id="{name}" {attrs}>{stops}</{typ}>')
    return '@'+name
paints={}
def haze(x,y,w,h,c,a=1,ang=0):
    if c not in paints:
        paints[c]=grad('fade'+c,[(0,c,1),(.22,c,.74),(.5,c,.32),(.8,c,.055),(1,c,0)])
    ellipse(x,y,w,h,paints[c],a,ang)
def glint(x,y,s,col='fff4d9',a=1,t=0):
    haze(x,y,1.7*s,1.7*s,col,a*.28)
    d=''
    for j in range(4):
        z=t+pi*.5*j
        dx,dy=cos(z),sin(z)
        d+='M'+xy(x-.068*s*dy,y+.068*s*dx)+'l'+xy(s*dx+.068*s*dy,s*dy-.068*s*dx)+' '+xy(-s*dx+.068*s*dy,-s*dy-.068*s*dx)+'Z'
    path(d,col,a);ellipse(x,y,s*.117,s*.117,'fffef6',a)
def line(x,y,u,v):return 'M'+xy(x,y)+'l'+xy(u,v)
class Batches:
    # Combine independent specks of like paint; split to avoid overlong paths.
    def __init__(self):self.table={}
    def push(self,key,d):self.table.setdefault(key,[]).append(d)
    def send(self):
        for (c,a,w),v in self.table.items():
            for j in range(0,len(v),450):path(''.join(v[j:j+450]),c,a,w)
        self.table.clear()
def turb(x,y,scale,octaves,seed,decay=.61):
    # Seam-free coordinate noise. x and y may be distorted before this function.
    gen=np.random.default_rng(seed)
    z=0.
    for j in range(octaves):
        v=gen.normal(size=(256,256))
        z=z+map_coordinates(v,[x/scale,y/scale],order=3,mode='grid-wrap')*decay**j
        scale*=.493
    return z
def contour(z,xs,ys,levels,smooth=.37):
    # Marching isobands of analytic fields; each band returns SVG polygons with holes.
    gen=contourpy.contour_generator(x=xs,y=ys,z=z,fill_type='OuterOffset')
    for t,col,alpha in levels:
        vs,offs=gen.filled(t,1e8);rings=[]
        for v,idx in zip(vs,offs):
            if len(v)<5:continue
            for b,e in zip(idx,idx[1:]):
                q=v[b:e]
                if len(q)<4 or np.ptp(q[:,0])+np.ptp(q[:,1])<smooth*3:continue
                pts=shp.get_coordinates(shp.simplify(shp.LineString(q),smooth,preserve_topology=False))
                if len(pts)>3:rings.append(poly(pts[:-1])+'Z')
        path(''.join(rings),col,alpha,extra=' fill-rule="evenodd"')
def finish():
    title='A Celebration of Earth'
    if any('id="inscription"' in s for s in A):title+=' — HAPPY NEW YEAR 2027 · LOVE &amp; PEACE'
    doc=['<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1920 1080" stroke-linecap="round" stroke-linejoin="round">','<title>'+title+'</title>','<defs>',*D,'</defs>',*A,'</svg>']
    HERE.with_suffix('.svg').write_text('\n'.join(doc)+'\n',encoding='utf8')


# 01 • Celestial field
group('deep-space')
sky=grad('space',[(0,'020414',1),(.47,'070e27',1),(.8,'04122b',1),(1,'01030d',1)],'v')
path('M0 0H1920V1080H0Z',sky)
haze(1040,81,870,661,'252966',.46)
haze(845,738,842,376,'075dcc',.34,-14)
haze(557,873,657,316,'5e2387',.58,-21)
haze(1435,622,602,338,'3242a2',.44,-18)
haze(932,314,558,416,'000212',.84)
rng=Random(SEED)
X=np.linspace(-10,1930,850);Y=np.linspace(-10,1090,480)
xx,yy=np.meshgrid(X,Y)
track=740-.29*(xx-866)+42*np.sin(xx/135)
nebula=turb(xx,yy*1.65,128,6,37)
mist=np.exp(-((yy-track+nebula*32)/115)**2*.52)
contour((nebula*.45+1.35)*mist,X,Y,[(.42,'614195',.057),(.88,'4178cd',.072),(1.44,'839bea',.068),(1.88,'e19fc9',.06),(2.29,'f6ded2',.055)],.85)
for j in range(160):
    a=rng.uniform(0,W)
    b=740-.29*(a-866)+42*sin(a/135)
    haze(a,rng.gauss(b,50),rng.uniform(40,207),rng.uniform(14,66),rng.choice(["556bb0","030419","00030c","a47795"]),rng.uniform(.08,.23),-14)
B=Batches()
for i in range(15820):
    x=rng.uniform(0,W)
    y=rng.uniform(0,H)
    if i<10200:y=rng.gauss(740-.29*(x-866)+42*sin(x/135),64)
    if not 0<y<H:continue
    if hypot((x-960)*.8,y-306)<236 and rng.random()<.84:continue
    size=rng.choices([.49,.74,1.05,1.41,1.89,2.45],[32,32,22,8,4,1])[0]
    c=rng.choice(['93bfff','f3f0ff','b4daff','d9dcff','ffdbac'])
    B.push((c,rng.choice([.32,.53,.78,.94]),size),line(x,y,.02,.02))
    if size>1.85:haze(x,y,3.9*size,3.9*size,c,.17)
B.send()
for i in range(73):
    x,y=rng.uniform(0,W),rng.uniform(0,H)
    if abs(x-960)>323 or y>490:glint(x,y,rng.uniform(3,10),rng.choice(['a7bfff','ffe3ba','ceeaff']),.83,.08)
end()


# 02 • Orthographic Earth / geography from Natural Earth
land,lakes,towns=json.loads((DATA/'Earth.json').read_text())
lat0,lon0,tilt=map(radians,(17,44,12))
def project(lon,lat):
    p=radians(lat); d=radians(lon)-lon0
    u=cos(p)*sin(d)
    v=sin(lat0)*cos(p)*cos(d)-cos(lat0)*sin(p)
    z=sin(lat0)*sin(p)+cos(lat0)*cos(p)*cos(d)
    # Invisible hemisphere continues away from the rim before clipping.
    m=R if z>0 else R*(1-z)/max(.0001,hypot(u,v))
    return cx+m*(u*cos(tilt)-v*sin(tilt)),cy+m*(u*sin(tilt)+v*cos(tilt)),z
def coastline(rings):
    result=[]
    for ring in rings:
        q=[project(*p) for p in ring]
        if max(p[2] for p in q)<-.03:continue
        points=shp.get_coordinates(shp.simplify(shp.LineString(q),.105,preserve_topology=False))
        if len(points)>3:result.append(poly(points[:-1])+'Z')
    return ''.join(result)
coast=coastline(land)
water=coastline(lakes)
D.append(f'<clipPath id="sphere"><circle cx="{cx}" cy="{cy}" r="{R}"/></clipPath>')
D.append(f'<clipPath id="terrain"><path d="{coast}" clip-rule="evenodd"/></clipPath>')
group('earth')
ocean=grad('pacific',[(0,'74dcfe',1),(.18,'238dcc',1),(.45,'094ba1',1),(.72,'032764',1),(1,'031232',1)],'rcx=".16" cy=".18" r=".86"')
ellipse(cx,cy,R,R,ocean)
group('daylight',' clip-path="url(#sphere)"')
path(coast,'31daca',.24,3.1)
path(coast,'54c9c6',.42,1.3)
path(coast,'4c7b66',extra=' fill-rule="evenodd"')
group('land',' clip-path="url(#terrain)"')
def region(lon,lat,w,h,c,angle,a):
    x,y,z=project(lon,lat)
    haze(x,y,w,h,c,a,angle)
for p in [(19,23,232,90,'bf9262',16,1),(12,21,165,81,'f0c17c',15,.95),
          (44,21,107,81,'d6965c',12,1),(55,34,118,54,'a58f71',24,.92),
          (95,44,129,61,'bd9d73',12,.9),(14,-22,78,60,'c88e51',13,.92),
          (25,-3,122,65,'135247',17,.93),(25,54,130,40,'3e5542',15,.94),
          (92,32,98,16,'edeee3',32,.84),(21,70,180,22,'bddbe4',19,.82)]:
    region(*p)
# Relative relief and pigment variation are procedural, not measured heights.
grid=np.linspace(-R,R,827)
u,v=np.meshgrid(grid/R,grid/R)
z=np.sqrt(np.maximum(0,1-u*u-v*v))
xg,yg=grid+cx,grid+cy
relief=turb(u+.24*z,v-.13*z,.063,5,SEED+97)
contour(relief,xg,yg,[(-.5,'242d2c',.11),(.37,'252537',.16),(1.37,'1d2a33',.24),(2.07,'252431',.27)],.35)
contour(-relief,xg,yg,[(.65,'fff1bd',.21),(1.58,'ffdec7',.21)],.38)
end()
path(water,'135598',extra=' fill-rule="evenodd"')
end()
end()


# 03 • Weather, terminator, population clusters, atmospheric scattering
group('air',' clip-path="url(#sphere)"')
haze(805,640,204,225,'65ceff',.28)
haze(1183,947,230,226,'231963',.35)
# Twisted fronts are carried on projected coordinates.
a=u+.21*z; b=v+.28*z
for x0,y0,scale,strength in [(-.69,-.02,.14,2.7),(.36,.74,.24,-3.75),(-.51,.63,.167,-2.86),
                           (.01,-.68,.165,2.9),(.64,.14,.18,-3.7),(.53,-.47,.12,2.8)]:
    dx=a-x0; dy=b-y0
    spin=strength*np.exp(-(dx*dx+dy*dy)/scale**2)
    a=x0+dx*np.cos(spin)-dy*np.sin(spin)
    b=y0+dx*np.sin(spin)+dy*np.cos(spin)
p=a+.066*turb(a,b,.24,5,163)
q=b+.043*turb(a,b,.21,5,164)+.074*np.sin(a*8+b*4)
wet=turb(p,q*2.5,.16,6,17,.705)
wet+=.56*turb(u,v,.028,3,42)
wet+=.47*np.cos(15*q-2*p)-.42*np.exp(-((u+.25)**2+(v+.27)**2)/.061)
wet=np.where(z>.015,wet,-6)
contour(wet,xg+1,yg+1,[(1.24,'081d4c',.31)],.51)
contour(wet,xg,yg,[(.14,'b5deff',.15),(.73,'e4f8ff',.26),(1.19,'f7fbff',.45),
                     (1.75,'fffefa',.63),(2.35,'ffffff',.87)],.319)
# Directional veil from day to night. Projected terminator, stylised twilight.
night=grad('terminator',[(0,'4cbcff',.1),(.21,'1153b1',.03),(.35,'072257',.28),
    (.44,'19295d',.64),(.5,'081844',.85),(.575,'030e2a',.952),(.86,'01061d',.964),(1,'041342',.87)],
    'x1=".1" y1=".3" x2=".9" y2=".7"')
ellipse(cx,cy,R,R,night)
group('lights',' clip-path="url(#terrain)"')
rng=Random(SEED+3)
B=Batches()
for lo,la,pop in towns:
    x,y,k=project(lo,la)
    twilight=(x-cx+.5*(y-cy))/R
    if k<.052 or twilight<-.12:continue
    power=min(1,(twilight+.12)*5)**1.3
    weight=max(.17,(pop/1400000)**.36)
    radius=min(5,weight*2.5)
    if weight>.34:
        haze(x,y,1+radius*2.4,1+radius*1.8,'ff9a29',power*.36)
    for j in range(1+int(13*weight**1.7)):
        dx=rng.gauss(0,radius);dy=rng.gauss(0,radius*.68)+.29*dx
        d=(dx*(x-cx)+dy*(y-cy))/R
        dx-=d*(1-k)*(x-cx)/R;dy-=d*(1-k)*(y-cy)/R
        size=rng.choice([.29,.45,.64,.82])
        col=rng.choice(['ff9838','ffbe65','ffe298','ffeead'])
        B.push((col,round(power*rng.uniform(.5,1),1),size),line(x+dx,y+dy,.12,.05))
    if pop>450000:B.push(('fffbdb',round(power,1),1.18),line(x,y,.16,0))
B.send()
end()
end()
# Limb, outer blue scatter and the upper-left sunrise
group('limb')
edge=grad('limbblue',[(0,'0b69db',0),(.82,'0a6eff',.015),(.897,'0a64ff',.14),
(.968,'268cff',.32),(.99,'67ceff',.64),(1,'bdfbff',.93)])
ellipse(cx,cy,R+1,R+1,edge)
falloff=grad('airglow',[(0,'1762ff',0),(.65,'1260ff',0),(.75,'1f8bff',.22),(.79,'127cff',.52),(.812,'2884ff',.22),(.87,'155cff',.078),(1,'254dfc',0)])
ellipse(cx,cy,R*1.27,R*1.27,falloff)
for i in range(108):
    t=pi+i*.028
    lum=exp(-((t-4.11)/.78)**2)
    x=cx+R*cos(t);y=cy+R*sin(t)
    for n,c,opacity in [(30,'2397ff',.17),(11,'80ecff',.41),(3,'f5ffff',.91)]:
        haze(x,y,n,19,c,lum*opacity,t*180/pi)
end()


# 04 • Individual launch vectors and ember paths
# Palettes run from afterglow to hot ionised white.
pigment={
 'honey':('e34a09','ff922d','ffdc82','fffbd8'),
 'sun':('f77610','ffbd53','ffe79a','fffef0'),
 'pearl':('678cff','b5dfff','f5faff','ffffff'),
 'red':('fb0331','ff1634','ff8881','fff6ca'),
 'pink':('ef145c','ff4e8c','ffbda2','fffaff'),
 'mint':('00b591','02f9bd','8cffe1','eeffef'),
 'violet':('7124ff','b774ff','e5baff','fff2ff'),
 'azure':('1442ff','248aff','76dcff','eefcff')}
def trajectories(seed,x,y,r,n,kind):
    rng=Random(SEED+seed)
    U=rng.uniform
    phase=U(0,tau)
    for i in range(n):
        theta=phase+tau*(i+U(-.41,.41))/n
        depth=U(-1,1)
        speed=sqrt(1-depth**2)*U(.9,1.04)
        drop=U(.073,.147)
        if kind=='ring':
            speed=U(.98,1.02)
            drop=.032
        if kind=='star':
            theta=phase+tau*(i%13)/13+rng.gauss(0,.026)
            speed=U(.65,1.06)
            drop=U(.05,.125)
        dx=cos(theta)*r*speed
        dy=sin(theta)*r*speed
        if kind=='willow':
            drop=U(.34,.83)
            dy=dy*.78-.25*r
        if kind=='peony':drop*=.58
        bow=U(-.036,.036)*r
        def point(t):
            spread=t*(1.54-.54*t)
            wind=bow*t*t+.026*r*t**3
            return (x+dx*spread+wind,y+dy*spread+r*drop*t*t)
        yield point,depth
def basic():
    group('launch-study')
    for at,depth in trajectories(104,378,329,308,317,'chrysanthemum'):
        path(poly([at(t/16) for t in range(1,17)]),'ffce69',.65,.96)
        ellipse(*at(1),1.94,1.94,'fff3bf')
    end()


# 05 • Light is built up as scattered colour, a hot core and then grains
def fire(seed,x,y,r,n,kind,pal,tip,energy=1):
    group('bloom-'+str(seed))
    rng=Random(SEED+1500+seed)
    U=rng.uniform; pick=rng.choice
    c0,c1,c2,c3=pigment[pal]
    t0,t1,t2,t3=pigment[tip]
    k=(r/260)**.48
    haze(x,y+.08*r,1.28*r,1.28*r,c0,.139*energy)
    haze(x,y,.69*r,.69*r,c0,.17*energy)
    if kind!='ring':
        for _ in range(18):
            a=U(0,tau); d=U(.1,.83)*r
            haze(x+d*cos(a),y+d*sin(a),.43*r,.23*r,pick((c0,c1,t0)),U(.021,.077)*energy,a*180/pi)
    mist,tail,grain=Batches(),Batches(),Batches()
    head=[]
    for at,depth in trajectories(seed,x,y,r,n,kind):
        near=.7+.28*depth
        hot=near*energy*U(.48,1.28)
        w=k*pick([.65,.83,1,1.33])
        start=U(.03,.28)
        if kind=='willow':start=U(.06,.34)
        if kind=='peony':start=U(.59,.93)
        if kind=='ring':start=U(.93,.994)
        if kind=='dust':start=U(.22,.9)
        burn=U(.76,1.02)
        if kind=='ring':burn=1.
        start=min(start,burn-.02)
        def stripe(a,b):
            # Exact cubic Hermite to SVG, without a polygonal trail
            x1,y1=at(a);x2,y2=at(b);m=(b-a)/.003
            u,v=at(a+.001);l,h=at(b-.001)
            return 'M'+xy(x1,y1)+'c'+xy((u-x1)*m,(v-y1)*m)+' '+xy(x2-x1+(l-x2)*m,y2-y1+(h-y2)*m)+' '+xy(x2-x1,y2-y1)
        trail=stripe(start,burn)
        tip0=burn-(burn-start)*U(.04,.22)
        if kind!='dust':
            mist.push((c0,round(.12*hot,2),round(6*w,2)),trail)
            mist.push((c1,round(.26*hot,2),round(2.4*w,2)),trail)
            if kind!='peony' and kind!='ring':
                tail.push((c2,round(hot*.66,1),round(.86*w,2)),stripe(start,tip0))
            if rng.random()<.79:
                tail.push((t1,round(hot,1),round(1.44*w,2)),stripe(tip0,burn))
        # Shards vary with distance from the break; some streaks fade completely.
        m=int((burn-start)*U(11,33)*k)+1
        if kind=='dust':m*=2
        for j in range(m):
            t=U(start,burn)
            gx,gy=at(t)
            dx,dy=at(t+U(.001,.013))
            jitter=(.22+t**2*1.66)*k
            if kind=='dust':jitter*=3
            size=pick([.52,.77,1.08,1.43,1.82])*k
            col=pick([c1,c2,c2,c3] if t<tip0 else [t1,t2,t3])
            key=(col,min(1,round(hot*U(.42,1.31)*5)/5),round(size,2))
            grain.push(key,line(gx+rng.gauss(0,jitter),gy+rng.gauss(0,jitter),dx-gx,dy-gy))
        x1,y1=at(burn)
        if rng.random()<(.55 if kind=='willow' else .91):
            glow=k*U(.62,1.9)*(.86+near*.32)
            if kind in ('peony','ring'):glow*=1.36
            head.append((x1,y1,glow,min(1,hot*1.28)))
            mist.push((t1,.13,round(6*k,2)),stripe((tip0+burn)*.5,burn))
    mist.send();tail.send();grain.send()
    for px,py,size,a in head:
        haze(px,py,size*8,size*8,t0,a*.65)
        haze(px,py,size*3.3,size*3.3,t1,a*.91)
        ellipse(px,py,size*.94,size*.94,t3 if a>.59 else t2,a)
        if rng.random()<.059:glint(px,py,size*4,t2,a*.81,.13)
    if kind not in ('ring','dust'):
        for v,c,a in [(.36,c0,.34),(.165,c1,.58),(.086,c2,.85),(.032,c3,.97)]:
            haze(x,y,r*v,r*v,c,a*energy)
    end()
def crown():
    fire(104,378,329,308,317,'chrysanthemum','honey','sun')
    fire(105,378,327,179,153,'peony','pink','red')
    fire(106,379,328,104,107,'star','sun','pearl')
    glint(378,328,21,'fff9db',.89,.09)


# 06 • A sequence of simultaneous breaks at different depths
group('festival')
def spray(seed,x,y,r,col,power=.8):
    fire(seed,x,y,r,round(r*.66),'dust',col,col,power)
# Far sparks and orbiting shells
spray(11,101,615,99,'sun')
spray(12,582,419,82,'pearl',.58)
spray(13,1777,154,103,'pink')
spray(14,1388,125,95,'sun')
spray(15,238,889,119,'honey')
spray(16,1220,629,64,'sun')
fire(17,98,146,104,97,'peony','azure','violet',.87)
fire(18,95,146,63,71,'star','violet','pearl')
fire(19,1290,102,90,108,'peony','red','pink',.91)
fire(20,1290,102,53,51,'chrysanthemum','honey','sun')
fire(21,592,121,105,103,'ring','violet','violet')
fire(22,592,121,84,79,'ring','azure','pearl')
fire(23,592,122,62,73,'ring','violet','pink')
fire(24,592,122,40,67,'star','azure','pearl')
# The large silver-gold willow on the right
fire(25,1547,237,326,259,'willow','sun','honey')
fire(26,1549,238,283,173,'willow','pearl','sun')
fire(27,1548,240,167,152,'chrysanthemum','azure','pearl')
fire(28,1551,239,123,75,'peony','azure','azure')
glint(1547,237,23,'fffdf4',1,.15)
fire(29,1856,465,176,151,'peony','red','pink')
fire(30,1857,466,114,88,'star','pink','sun')
# The main golden chrysanthemum
crown()
# Lower tier
fire(31,123,600,156,143,'chrysanthemum','red','pink')
fire(32,123,601,114,102,'peony','pink','pearl')
fire(33,541,602,142,108,'peony','azure','azure')
fire(34,541,602,95,91,'chrysanthemum','violet','pearl')
fire(35,370,721,188,156,'star','mint','pearl')
fire(36,370,721,169,144,'peony','mint','mint')
fire(37,369,718,97,91,'chrysanthemum','sun','sun')
fire(38,1361,570,151,122,'chrysanthemum','mint','mint')
fire(39,1361,570,92,71,'peony','mint','pearl')
fire(40,1644,667,213,204,'chrysanthemum','pink','red')
fire(41,1644,667,154,122,'peony','red','pearl')
fire(42,1645,667,117,85,'willow','sun','sun')
fire(43,1838,793,90,75,'dust','azure','pearl')
fire(44,1447,817,114,127,'star','violet','pink')
fire(45,1447,817,98,90,'peony','violet','pearl')
end()


# 07 • The message. Measure the ink of each glyph before centring the line.
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
bodoni=TTFont(DATA/'bodoni/BodoniModa_400Regular.ttf')
jost=TTFont(DATA/'jost/Jost_400Regular.ttf')
def lettering(font,words,middle,width,height,tracking):
    letters=font.getGlyphSet()
    cmap=font.getBestCmap()
    cursor=0
    place=[]
    extremes=[]
    for ch in words:
        g=letters[cmap[ord(ch)]]
        if ch!=' ':
            bounds=BoundsPen(letters)
            g.draw(bounds)
            l,b,r,t=bounds.bounds
            place.append((g,cursor))
            extremes.extend([(cursor+l,b),(cursor+r,t)])
        cursor+=g.width+tracking*font['head'].unitsPerEm
    u,v=np.array(extremes).T
    sx=width/np.ptp(u);sy=height/np.ptp(v)
    ox=960-sx*(max(u)+min(u))/2
    base=middle+sy*(max(v)+min(v))/2
    pen=SVGPathPen(letters,ntos=f)
    for g,p in place:
        g.draw(TransformPen(pen,(sx,0,0,-sy,ox+sx*p,base)))
    return pen.getCommands()
group('inscription')
haze(957,232,379,244,"020416",.54)
gold=grad('brilliant',[(0,'ffdc84',1),(.18,'fffde3',1),(.42,'ffdf91',1),(.57,'f6b451',1),(.61,'ec9d38',1),(.79,'ffe8a7',1),(.95,'fff4d0',1),(1,'ffcd66',1)],'v')
ivory=grad('ivory',[(0,'fff5ce',1),(.42,'ffffff',1),(1,'ffdf94',1)],'v')
def emboss(d,main):
    dy=2.5 if main else 1.4
    for t,c,w,a in [(6,'0d0c16',6,.62),(3,'773308',1.8,.84),(2,'c06b25',1,.92),(-1,'fffbe6',1.2,.84)]:
        if not main and t>2:continue
        add(f'<g transform="translate(0 {f(t*dy/2.5)})">')
        path(d,c,a,w);end()
    if main:
        for w,a in [(24,.018),(15,.032),(7,.078),(4,.24)]:
            path(d,'ffbf49',a,w)
    path(d,gold if main else ivory)
    path(d,'fff1b5',.91,1.05 if main else .46)
def words():
    year=lettering(bodoni,"2027",299,498,166,.018)
    wish=lettering(jost,"HAPPY NEW YEAR",164,475,34,.159)
    peace=lettering(jost,"LOVE & PEACE",441,321,27,.151)
    emboss(wish,False)
    emboss(year,True)
    emboss(peace,False)
words()
for s in [-1,1]:
    x=960+180*s
    path(f'M{x} 440.65l{73*s} .8l{-73*s} .7Z','ffdb94')
    glint(x,441,5.6,'fff0b8',.97)
end()


# 08 • Gold comets, secondary glitter, sunrise and finishing accents
def comet(seed,x0,y0,x1,y1,arch,width,tone,amount=1):
    rng=Random(SEED+seed)
    U=rng.uniform
    c0,c1,c2,c3=pigment[tone]
    def at(t):
        x=x0+(x1-x0)*t
        y=y0+(y1-y0)*t-4*arch*t*(1-t)
        return x,y
    dust=Batches()
    for j in range(17):
        a=U(0,.72);b=U(a+.08,1)
        rise=U(-1,1)*width
        def point(t):
            x,y=at(t)
            return x,y+rise*(1-t)**1.44
        d=poly([point(a+(b-a)*k/20) for k in range(21)])
        path(d,c0,.047*amount,U(2.2,8.1))
        path(d,c1,.21*amount,U(.18,.96))
    for j in range(1050):
        t=U(.015,1)
        x,y=at(t)
        puff=(.4+width*(1-t)**.82)*U(.19,2.8)
        X=x+rng.gauss(0,puff);Y=y+rng.gauss(0,puff)
        t2=t+U(.00025,.0041)
        dx,dy=at(t2)
        size=.24+U(0,1)**3*1.86
        dust.push((rng.choice([c1,c2,c2,c3]),round(amount*U(.34,1),1),round(size,1)),line(X,Y,dx-x,dy-y))
        if rng.random()<.038:haze(X,Y,size*6,size*6,c1,.4*amount)
    dust.send()
    for radius,col,al in [(40,c0,.37),(19,c1,.66),(9,c2,.84),(5,c3,.9)]:
        haze(x1,y1,radius,radius,col,amount*al)
    glint(x1,y1,14,c3,amount,.27)
group('finale')
for index,args in enumerate([
    (-51,1048,634,736,112,14,'sun',.98),(-43,1025,564,807,73,12,'honey',.88),
    (11,1072,683,866,65,15,'pearl',.78),(77,1085,528,894,33,9,'sun',.9),
    (1983,1065,1293,725,108,17,'sun',1),(2010,1019,1348,771,67,10,'pearl',.9),
    (1830,1086,1253,910,41,10,'honey',.85),(1890,1090,1491,918,43,12,'sun',.88)
]):
    comet(300+index,*args)
# Currents of sparse distant sparks
rng=Random(371)
B=Batches()
for x,y,r0,c in [(378,337,340,'sun'),(1547,306,349,'sun'),(1644,680,234,'pink'),
                 (131,597,188,'red'),(386,725,173,'mint'),(553,586,169,'pearl'),(1443,803,123,'violet')]:
    c0,c1,c2,c3=pigment[c]
    for _ in range(int(r0*7)):
        a=rng.uniform(0,tau)
        u=rng.gauss(.853,.243)
        X=x+r0*cos(a)*u
        Y=y+r0*sin(a)*u+19*u*u
        if 690<X<1225 and Y<494:continue
        if hypot(X-cx,Y-cy)<260:continue
        v=rng.uniform(.05,1.45)
        al=round(rng.uniform(.25,.92),1)
        B.push((rng.choice([c1,c2,c3]),al,rng.choice([.4,.6,.9,1.32])),line(X,Y,cos(a)*v,(sin(a)+.21)*v))
        if rng.random()<.054:haze(X,Y,v*4+.8,v*4+.8,c1,.39)
B.send()
# Atmospheric caustic and horizontal flare tangent to the dawn
for x,y,w,h,c,a,t in [(844,543,178,72,'008bff',.32,-23),(839,546,89,29,'45bbff',.46,-27),
    (840,545,44,16,'d4ffff',.72,-27),(840,545,148,1.65,'5dbfff',.81,0),
    (843,545,24,8,'ffffff',.91,-30),(1004,517,72,7,'237eff',.36,9)]:
    haze(x,y,w,h,c,a,t)
glint(841,545,23,'eeffff',.99,.08)
# Small hand-set star above the words
for s in (-1,1):
    path('M'+xy(960+17*s,104.3)+f'l{110*s} .8l{-110*s} .7Z','f6cd7a',.92)
    ellipse(960+34*s,105,2,2,'ffefab')
glint(960,105,18,'ffdc84',1)
for x,y,d in [(771,220,18),(921,222,11),(1078,367,15),(1170,217,13)]:
    glint(x,y,d,'fffcd8',.94,.31)
end()

# Small secondary breaks within the main shells
def hot_core(x,y,size,col,n,wind):
    c0,c1,c2,c3=pigment[col]
    rng=Random(SEED+x)
    U=rng.uniform
    for r,c,t in [(1.2,c0,.2),(.44,c1,.34),(.18,c2,.55)]:
        haze(x,y,size*r,size*r,c,t)
    vapour,white=Batches(),Batches()
    for _ in range(n):
        a=U(0,tau); r=size*U(.09,1.15)
        dx=r*cos(a);dy=r*sin(a)
        bend=r*U(.03,.19)
        def pt(t):
            return x+t*dx+wind*t*t,y+t*dy+bend*t**3
        t0=U(0,.29)
        if rng.random()<.39:
            d=poly([pt(t0+i*(1-t0)/8) for i in range(9)])
            vapour.push((c2,.18,1.72),d)
            white.push((c3,.81,.57),d)
        for _ in range(int(r/4)):
            t=U(t0,1.09)
            px,py=pt(t)
            s=rng.choice([.26,.34,.46,.65,.83,1.18])
            line1=line(px+rng.gauss(0,t*1.3),py+rng.gauss(0,t*1.3),dx*.013,dy*.013)
            white.push((rng.choice([c2,c3]),rng.choice([.44,.7,1]),s),line1)
    vapour.send();white.send()
    haze(x,y,19,19,c2,.82)
    haze(x,y,9,9,'fffeee',.96)
    glint(x,y,min(size*.4,22),'fff8e3',1,.111)
for args in [(378,328,93,'sun',186,3),(1547,237,91,'pearl',150,7),(1645,668,92,'sun',102,-6),
    (1361,570,56,'pearl',88,-3),(370,721,63,'sun',101,1),(541,602,41,'pink',82,3),
    (123,600,67,'sun',88,1),(1447,817,34,'pearl',76,-2),(1856,465,54,'red',64,2)]:
    hot_core(*args)
# Smouldering amber fragments on a longer fall
rng=Random(431)
debris=Batches()
for x,y,r,total in [(378,329,312,126),(1547,297,319,107),(1644,667,205,89),(370,721,155,78)]:
    for j in range(total):
        t=rng.uniform(0,tau)
        speed=rng.uniform(.63,1.04)
        qx=x+cos(t)*speed*r
        qy=y+sin(t)*speed*r+(.27 if x==1547 else .145)*r
        if qy<510 and 682<qx<1236:continue
        dx=cos(t)*rng.uniform(3,46)
        dy=sin(t)*rng.uniform(3,35)+21
        grav=rng.uniform(5,49)
        for k in range(21):
            u=rng.uniform(-.21,1)
            X=qx+u*dx+rng.gauss(0,1.3)
            Y=qy+u*dy+u*u*grav+rng.gauss(0,1.3)
            if 683<X<1236 and Y<517:continue
            c=rng.choice(['ff932b','ffcc65','fff5b2'])
            debris.push((c,round((1-u*.8)*rng.uniform(.28,.82),1),rng.choice([.38,.56,.78,1.07])),line(X,Y,dx*.031,(dy+2*u*grav)*.031))
            if rng.random()<.026:haze(X,Y,3.6,3.6,'ffa033',.55)
debris.send()


finish()
