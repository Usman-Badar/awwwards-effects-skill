#!/usr/bin/env python3
"""Search the Awwwards effects library by meaning, not only exact words.
Usage: find_effect.py <free text query> [--cat SLUG] [--lib LIB] [-n 12]
       find_effect.py --show <id>      (paths, files, visuals, notes pointer)
Examples:
  find_effect.py liquid image distortion on hover
  find_effect.py horizontal scroll pinned gallery --cat scroll-animation
  find_effect.py cursor follow trail --lib GSAP
Ranks with BM25 over: titles, folder names, stack, techniques, file names and the actual
source code/comments/CSS of each demo, with synonym expansion (e.g. liquid->displacement,noise,turbulence).
"""
import json,os,sys,re,math,collections
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ix=json.load(open(f"{R}/references/index.json"))
SYN={
 'liquid':'displacement distort turbulence noise ripple fluid flowmap wave gooey metaball',
 'distortion':'displacement distort ripple warp noise shader uniform',
 'distort':'displacement distortion warp shader',
 'fluid':'flowmap liquid smoke fbo simulation navier',
 'cursor':'mouse pointer follow trail magnetic custom',
 'trail':'image trail follow mousemove cursor pool',
 'follow':'lerp quickto cursor mouse smooth',
 'smooth':'lenis lerp inertia easing momentum',
 'parallax':'yPercent scrub depth layers speed',
 'pin':'pinned sticky pinning scrolltrigger',
 'pinned':'pin sticky scrolltrigger',
 'horizontal':'x xPercent scrollwidth sideways',
 'reveal':'clip-path mask inset yPercent stagger',
 'mask':'clip-path overflow hidden inset',
 'text':'splittext splittype splitting chars words lines typography letters',
 'typography':'text splittext chars words',
 'letters':'chars splittext split',
 'slider':'carousel slideshow swiper draggable gallery slides',
 'carousel':'slider draggable infinite loop',
 'transition':'barba swup taxi pushstate wipe overlay view-transition',
 'menu':'navigation nav hamburger overlay fullscreen',
 'nav':'menu navigation',
 'hamburger':'menu toggle burger',
 '3d':'three perspective preserve-3d rotatex rotatey webgl r3f',
 'particles':'points instanced gpgpu canvas',
 'background':'gradient noise canvas shader particles',
 'gradient':'shader noise background mesh',
 'grid':'flip masonry tiles draggable infinite',
 'physics':'matter rapier cannon gravity bodies',
 'svg':'path stroke-dashoffset morph drawsvg filter',
 'draw':'stroke-dashoffset drawsvg path',
 'morph':'morphsvg path shape',
 'hero':'intro loader landing header',
 'loader':'preloader intro counter hero',
 'marquee':'infinite ticker loop xPercent',
 'tilt':'perspective rotatex rotatey mouse card',
 'magnetic':'mouse button hover quickto elastic',
 'zoom':'scale flip expand preview',
 'expand':'flip zoom fullscreen detail',
 'glitch':'rgb split chromatic aberration postprocessing',
 'rgb':'split chromatic glitch aberration',
 'blur':'filter backdrop gaussian',
 'spotlight':'radial-gradient mouse light flashlight mask',
 'sticky':'pin scrolltrigger position-sticky stack',
 'stack':'sticky cards pin scale',
 'video':'videotexture mp4 playback',
 'bubble':'metaball gooey circle',
 'water':'ripple fluid displacement shader',
 'scroll':'scrolltrigger lenis scrub wheel',
 'drag':'draggable pointerdown inertia',
 'accordion':'expand collapse height',
 'counter':'number count loader percent',
 'image':'img texture picture photo',
 'gallery':'images grid slider carousel',
}
def toks(s): return re.findall(r'[a-z][a-z0-9\-]{1,}',s.lower())
deep={}
import glob
for _f in glob.glob(f"{R}/references/deep/*.md"):
    for _b in re.split(r'^### ',open(_f,encoding='utf-8',errors='ignore').read(),flags=re.M)[1:]:
        _id=_b.split()[0];deep[_id]=_b
def deep_of(i): return deep.get(i,'')
docs={};tf={}
for e in ix:
    d=f"{R}/assets/source/{e['cslug']}/{e['num']}";w=collections.Counter()
    meta=' '.join([e['cslug'],e['folder'],e['title'],e['readme'],e.get('name',''),e.get('summary','')]+e.get('tags',[])+e['libs']+e['tech']+[f[0] for f in e['files']])
    for t in toks(meta): w[t]+=4
    for t in toks(deep_of(e['id'])): w[t]+=3
    for rel,_,_ in e['files']:
        try: txt=open(f"{d}/{rel}",encoding='utf-8',errors='ignore').read()
        except: continue
        for t in toks(txt[:60000]): w[t]+=1
    docs[e['id']]=sum(w.values());tf[e['id']]=w
N=len(ix);avg=sum(docs.values())/N
df=collections.Counter(t for w in tf.values() for t in w)
def score(e,q):
    w=tf[e['id']];s=0
    for t,wt in q.items():
        f=w.get(t,0)
        if not f:continue
        idf=math.log(1+(N-df[t]+.5)/(df[t]+.5))
        s+=wt*idf*(f*2.2)/(f+1.2*(.25+.75*docs[e['id']]/avg))
    return s
def main():
    a=sys.argv[1:];kw=[];cat=lib=None;n=12;show=None;i=0
    while i<len(a):
        if a[i]=='--cat':cat=a[i+1];i+=2
        elif a[i]=='--lib':lib=a[i+1].lower();i+=2
        elif a[i]=='-n':n=int(a[i+1]);i+=2
        elif a[i]=='--show':show=a[i+1];i+=2
        else:kw.append(a[i]);i+=1
    if show:
        e=next((x for x in ix if x['id']==show),None)
        if not e:sys.exit('unknown id')
        print(json.dumps({k:e.get(k) for k in('id','name','summary','tags','folder','libs','tech','loc')},indent=1))
        _sd=f"{R}/assets/source/{show}/"
        print('source dir :',_sd if os.path.isdir(_sd) else 'not included (use notes + core snippet)')
        for suf in('','_detail'):
            p=f"{R}/assets/visuals/{e['cslug']}/{e['num']}{suf}.jpg"
            print('visual     :',p if os.path.exists(p) else 'none')
        print('deep notes :',f"{R}/references/deep/{e['cslug']}.md  (search '### {show} ')")
        print('notes      :',f"{R}/references/effects/{e['cslug']}.md  (search '### {show} ')")
        print('orig files :');[print('  ',f[0],f[1],'lines') for f in e['files'][:15]];return
    q=collections.Counter()
    for t in toks(' '.join(kw)):
        q[t]+=2
        for s in SYN.get(t,'').split():q[s]+=0.6
    res=[]
    for e in ix:
        if cat and cat.lower() not in e['cslug']:continue
        if lib and not any(lib in l.lower() for l in e['libs']):continue
        s=score(e,q)
        if s>0:
            for t in toks(' '.join(kw)):
                if len(t)>3 and t.rstrip('s') in e['cslug']:s*=1.5
        if s>0:res.append((s,e))
    res.sort(key=lambda x:-x[0])
    for s,e in res[:n]:
        print(f"{e['id']:30} {s:5.1f}  {e.get('name',e['folder'])[:38]:38} | {', '.join(e['libs'][:4])} | {', '.join(e['tech'][:3])}")
    print(f"-- top {min(n,len(res))} of {len(res)}. Next: --show <id>, open its visual, read notes.")
main()
