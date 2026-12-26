# v4 design system for @alhammadiahmad.ae (rebuilt 7 Dec 2026 from published output)
import os, asyncio, base64
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__))
FD='/home/claude/render/node_modules/@fontsource'
WHITE="#FFFFFF"; TINT="#F2EFE8"; INK="#3A3634"; MUTE="#76706B"; MAR="#7A2B2E"; ORG=ORG2=MAR
LINE="#E3E0DC"; GOLD=("#BE8A4E","#C99A62","#D4AB78","#DDBC90","#E6CDAA"); GRAD=f"color:{MAR}"; SOFT="#F4EEE6"
AR=f"{FD}/noto-kufi-arabic/files"; LA=f"{FD}/arimo/files"; LE=None; TT=None; F='Kufi'; IG=None; WA=None; SK=None
def _ff():
  css=''
  for fam in ('Kufi','Readex','Plex','Montserrat'):
    for w in (400,500,600,700):
      css+=f"@font-face{{font-family:'{fam}';font-weight:{w};src:url('file://{AR}/noto-kufi-arabic-arabic-{w}-normal.woff2');unicode-range:U+0600-06FF,U+0750-077F,U+08A0-08FF,U+FB50-FDFF,U+FE70-FEFF,U+200C-200E,U+2010-2011,U+204F,U+2E41;}}\n"
      aw=700 if w>=600 else 400
      css+=f"@font-face{{font-family:'{fam}';font-weight:{w};src:url('file://{LA}/arimo-latin-{aw}-normal.woff2');unicode-range:U+0000-00FF,U+2000-206F,U+20AC,U+2122,U+2190-21FF;}}\n"
  return css
CSS=_ff()
def _b64(p): return 'data:image/png;base64,'+base64.b64encode(open(p,'rb').read()).decode()
LOGO=_b64(f'{D}/assets/logo.png'); SKYL=_b64(f'{D}/assets/sky_line.png'); FRAME=_b64(f'{D}/assets/cover_frame.png')

P={'alert':'<path d="M12 3 2 20h20L12 3z"/><path d="M12 10v4M12 17h.01"/>',
'arrowd':'<path d="M12 5v14M6 13l6 6 6-6"/>','arrowl':'<path d="M19 12H5M11 6l-6 6 6 6"/>',
'bookmark':'<path d="M6 3h12v18l-6-4-6 4z"/>',
'build':'<path d="M4 21V9l8-5 8 5v12"/><path d="M9 21v-6h6v6M3 21h18"/>',
'cal':'<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
'chat':'<path d="M21 11.5a8.5 8.5 0 0 1-12.3 7.6L3 21l1.9-5.7A8.5 8.5 0 1 1 21 11.5z"/>',
'crane':'<path d="M6 21V3l12 4H6M10 21H3M14 7v6M12 13h4v3h-4z"/>',
'key':'<circle cx="7.5" cy="15.5" r="4.5"/><path d="m10.7 12.3 9.3-9.3M17 6l3 3M14 9l2 2"/>',
'scale':'<path d="M12 3v18M7 21h10M5 7h14"/><path d="M5 7l-3 7a3.5 3.5 0 0 0 6 0zM19 7l-3 7a3.5 3.5 0 0 0 6 0z"/>',
'search':'<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/>',
'send':'<path d="M22 2 11 13M22 2l-7 20-4-9-9-4z"/>',
'shield':'<path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/>',
'tag':'<path d="M3 12V3h9l9 9-9 9z"/><circle cx="7.5" cy="7.5" r="1.5"/>',
'up':'<path d="M3 17l6-6 4 4 8-8"/><path d="M15 7h6v6"/>'}
ICON=P
def ic(n,c=MAR,s=46,w=1.3): return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round">{P[n]}</svg>'
WAI=lambda c,s: f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M21 11.5a8.5 8.5 0 0 1-12.3 7.6L3 21l1.9-5.7A8.5 8.5 0 1 1 21 11.5z"/><path d="M9 8.5c0 3.5 3 6.5 6.5 6.5l1-1.6-2-1-1 .8c-1-.4-2.3-1.7-2.7-2.7l.8-1-1-2z"/></svg>'

g=lambda t: f'<span style="color:{MAR}">{t}</span>'
ltr=lambda t: f'<span dir="ltr" style="unicode-bidi:isolate">{t}</span>'
def dots(rev=False,s=16):
  d=f'<i style="display:inline-block;width:{s}px;height:{s}px;background:{GOLD[0]};transform:rotate(45deg)"></i>'
  l=f'<i style="display:inline-block;width:{s*4}px;height:2px;background:{GOLD[1]}"></i>'
  return f'<span style="display:inline-flex;align-items:center;gap:{s}px;direction:ltr">{d+l if rev else l+d}</span>'
def foot(h=1350):
  b=40 if h==1350 else 240
  return f'''<div style="position:absolute;left:84px;right:84px;bottom:{b+28}px;display:flex;align-items:center;gap:22px;direction:ltr">
<b style="font-family:Kufi;font-size:21px;color:{INK}">@alhammadiahmad.ae</b><i style="flex:1;height:2px;background:linear-gradient(90deg,{GOLD[0]},{GOLD[4]})"></i>
<span style="width:34px;height:34px;border:1.5px solid {INK};border-radius:50%;display:inline-flex;align-items:center;justify-content:center">{ic('chat',INK,18,2)}</span>
<b style="font-family:Kufi;font-size:21px;color:{INK}">056 667 8643</b></div>'''
BLD=[(40,930,90),(150,860,120),(300,1040,70),(390,740,150),(560,880,90),(680,820,130),(840,1000,80),(940,900,110)]
def towers(h):
  off=0 if h==1350 else 500
  return ''.join(f'<i style="position:absolute;left:{x}px;top:{t+off}px;width:{w}px;bottom:0;border-radius:18px 18px 0 0;background:rgba(255,255,255,.32)"></i>' for x,t,w in BLD)
def page(body,n=None,tot=6,h=1350,tint=False,skyline=True,sky_op=1,sky_b=0,logo=True):
  bg=TINT if tint else f'linear-gradient(180deg,#FFFFFF 0%,#FBFAF9 45%,#F7F6F4 100%)'
  cnt=f'<div dir="ltr" style="position:absolute;right:72px;top:92px;font-family:Kufi;font-weight:700;font-size:25px;letter-spacing:3px;color:{GOLD[0]}">{n:02d} — {tot:02d}</div>' if n else ''
  lg=f'<img src="{LOGO}" style="position:absolute;left:455px;top:55px;width:170px;mix-blend-mode:multiply">' if logo else ''
  return f'''<div style="position:relative;width:1080px;height:{h}px;overflow:hidden;background:{bg}">{towers(h) if (tint and skyline) else ''}{lg}{cnt}{body}{foot(h)}</div>'''
def num(n): return f'<div style="display:flex;align-items:center;gap:20px;direction:ltr;justify-content:flex-end">{dots(False,14)}<b style="font-family:Kufi;font-size:34px;color:{MAR}">{n}</b></div>'
def head(n,title,sub='',top=250):
  s=f'<div style="font-size:30px;color:{MUTE};line-height:1.6;margin-top:6px">{sub}</div>' if sub else ''
  return f'<div style="position:absolute;right:84px;left:84px;top:{top}px">{num(n)}<div style="font-family:Kufi;font-weight:700;font-size:66px;line-height:1.45;margin-top:22px;color:{MAR}">{title}</div>{s}</div>'
CARD=f"background:linear-gradient(90deg,#FFFFFF,#F4F3F1);border:1.5px solid {LINE};border-radius:24px;box-shadow:0 6px 18px rgba(60,50,45,.04)"
def item(icn,t,d):
  return f'<div style="{CARD};position:relative;overflow:hidden;display:flex;align-items:center;justify-content:space-between;gap:26px;padding:28px 40px 28px 30px"><i style="position:absolute;right:0;top:18px;bottom:18px;width:6px;border-radius:6px 0 0 6px;background:{GOLD[0]}"></i><div><div style="font-family:Kufi;font-weight:700;font-size:33px;color:{INK}">{t}</div><div style="font-size:25px;color:{MUTE};margin-top:6px;line-height:1.55">{d}</div></div><div style="width:88px;height:88px;border-radius:50%;background:{SOFT};display:flex;align-items:center;justify-content:center;flex:none">{ic(icn,MAR,46,1.3)}</div></div>'
def stack(items,top): return f'<div style="position:absolute;right:84px;left:84px;top:{top}px;display:flex;flex-direction:column;gap:24px">{"".join(items)}</div>'
def src(t,h=1350): return f'<div style="position:absolute;right:84px;left:84px;bottom:{125 if h==1350 else 310}px;font-size:19px;color:{MUTE};line-height:1.8">{t}</div>'
def photo(top,hh=430,l=60,r=60): return f'<img src="{FRAME}" style="position:absolute;left:{l}px;right:{r}px;top:{top}px;width:{1080-l-r}px;height:{hh}px;object-fit:cover;border-radius:40px">'
def cover(kick,title,sub,tint=False,tot=6):
  return (page(f'''{photo(220,430)}
<div style="position:absolute;right:60px;left:60px;top:690px;text-align:center">
<div>{dots()}</div>
<div style="font-size:29px;color:{MUTE};margin-top:24px">{kick}</div>
<div style="font-family:Kufi;font-weight:700;font-size:62px;line-height:1.4;color:{MAR};margin-top:14px">{title}</div>
<div style="font-size:30px;color:{MUTE};margin-top:14px">{sub}</div></div>''',1,tot,1350,tint),1350)
def closing(n,kick,big,body,cta,disc,tint=False,tot=6):
  return (page(f'''<div style="position:absolute;right:90px;left:90px;top:250px;text-align:right">
<div style="text-align:left">{dots(True)}</div>
<div style="font-family:Kufi;font-weight:500;font-size:32px;color:{MUTE};margin-top:26px">{kick}</div>
<div style="font-family:Kufi;font-weight:700;font-size:84px;line-height:1.3;color:{INK};margin-top:14px">{big}</div>
<div style="font-size:33px;line-height:1.7;color:{INK};margin-top:20px">{body}</div></div>
<div style="position:absolute;right:90px;left:90px;top:790px;{CARD};border-radius:28px;padding:30px 34px;display:flex;align-items:center;justify-content:space-between"><b style="font-family:Kufi;font-size:33px;color:{INK}">{cta}</b>{ic('chat',INK,38,1.6)}</div>
<div style="position:absolute;right:90px;left:90px;top:930px;height:152px;box-sizing:border-box;background:{MAR};border:3px solid {GOLD[2]};border-radius:80px;display:flex;align-items:center;justify-content:space-between;padding:0 28px 0 46px">
<div style="color:#fff"><div style="font-family:Kufi;font-weight:700;font-size:36px">كلمني واتساب</div><div dir="ltr" style="font-family:Kufi;font-weight:700;font-size:34px;text-align:right">056 667 8643</div></div>
<div style="width:104px;height:104px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center">{WAI(MAR,58)}</div></div>
{src(disc).replace('bottom:125px','top:1155px')}''',n,tot,1350,tint),1350)
def story(body,tint=False,skyline=True):
  sk=''
  if skyline and not tint: sk=f'<img src="{SKYL}" style="position:absolute;left:0;top:1215px;width:1080px;mix-blend-mode:multiply;opacity:.9">'
  return (page(sk+body,None,0,1920,tint,skyline),1920)

async def _shoot(S,outdir):
  from playwright.async_api import async_playwright
  async with async_playwright() as p:
    b=await p.chromium.launch(); pg=await b.new_page(device_scale_factor=1)
    for k,(html,h) in S.items():
      doc=f'<!doctype html><html dir="rtl"><head><meta charset="utf-8"><style>{CSS} *{{margin:0;padding:0}} body{{font-family:Kufi;font-weight:400;color:{INK};width:1080px}}</style></head><body>{html}</body></html>'
      fn=f'{outdir}/tmp_{k}.html'; open(fn,'w').write(doc)
      await pg.set_viewport_size({'width':1080,'height':h}); await pg.goto('file://'+fn); await pg.wait_for_timeout(250)
      await pg.screenshot(path=f'{outdir}/{k}.png')
    await b.close()
def render(S,outdir,jpgdir):
  outdir=os.path.join(D,outdir); os.makedirs(outdir,exist_ok=True); os.makedirs(jpgdir,exist_ok=True)
  # posts first so teaser stories can embed post-1.png
  order=sorted(S,key=lambda k:(k.startswith('story'),k)); S={k:S[k] for k in order}
  asyncio.run(_shoot(S,outdir))
  ims=[]
  for k in S:
    im=Image.open(f'{outdir}/{k}.png').convert('RGB'); im.save(f'{jpgdir}/{k}.jpg',quality=92); ims.append(im)
  W=300; cols=5; rows=(len(ims)+cols-1)//cols; RH=560
  sh=Image.new('RGB',(cols*(W+10),rows*RH),'white')
  for i,im in enumerate(ims):
    t=im.resize((W,int(im.height*W/im.width))); sh.paste(t,((i%cols)*(W+10),(i//cols)*RH))
  sh.save(os.path.join(D,'sheet.jpg'),quality=85)

# ---- variety helpers (9 Dec 2026) ----
def dpage(body,n=None,tot=6,h=1350):
  """solid maroon page, white text, inverted logo"""
  cnt=f'<div dir="ltr" style="position:absolute;right:72px;top:92px;font-family:Kufi;font-weight:700;font-size:25px;letter-spacing:3px;color:{GOLD[3]}">{n:02d} — {tot:02d}</div>' if n else ''
  lg=f'<img src="{LOGO}" style="position:absolute;left:455px;top:55px;width:170px;filter:invert(1);mix-blend-mode:screen">'
  b=40 if h==1350 else 240
  ft=f'''<div style="position:absolute;left:84px;right:84px;bottom:{b+28}px;display:flex;align-items:center;gap:22px;direction:ltr">
<b style="font-family:Kufi;font-size:21px;color:#fff">@alhammadiahmad.ae</b><i style="flex:1;height:2px;background:linear-gradient(90deg,{GOLD[2]},{GOLD[4]})"></i>
<span style="width:34px;height:34px;border:1.5px solid #fff;border-radius:50%;display:inline-flex;align-items:center;justify-content:center">{ic('chat','#fff',18,2)}</span>
<b style="font-family:Kufi;font-size:21px;color:#fff">056 667 8643</b></div>'''
  rings=''.join(f'<i style="position:absolute;left:{-260+i*40}px;bottom:{-260+i*40}px;width:{760-i*80}px;height:{760-i*80}px;border:1.5px solid rgba(230,205,170,.{14-i*2});border-radius:50%"></i>' for i in range(5))
  return f'<div style="position:relative;width:1080px;height:{h}px;overflow:hidden;background:radial-gradient(120% 90% at 85% 0%,#8E3538 0%,{MAR} 55%,#5E1F22 100%);color:#fff">{rings}{lg}{cnt}{body}{ft}</div>'
def cover_type(kick,big,title,sub,tint=False,tot=6):
  """typographic cover: one huge word/number"""
  return (page(f'''<div style="position:absolute;right:70px;left:70px;top:230px;text-align:center">
<div>{dots()}</div><div style="font-size:30px;color:{MUTE};margin-top:20px">{kick}</div>
<div style="font-family:Kufi;font-weight:700;font-size:250px;line-height:1.15;color:{MAR};margin-top:10px">{big}</div>
<div style="font-family:Kufi;font-weight:700;font-size:58px;line-height:1.45;color:{INK};margin-top:10px">{title}</div>
<div style="font-size:30px;color:{MUTE};margin-top:18px">{sub}</div></div>''',1,tot,1350,tint),1350)
def cover_dark(kick,big,title,sub,tot=6):
  return (dpage(f'''<div style="position:absolute;right:80px;left:80px;top:250px;text-align:right">
<div style="text-align:left">{dots(True)}</div>
<div style="font-size:32px;color:{GOLD[4]};margin-top:30px">{kick}</div>
<div dir="ltr" style="font-family:Kufi;font-weight:700;font-size:210px;line-height:1.1;color:#fff;text-align:right;margin-top:10px">{big}</div>
<div style="font-family:Kufi;font-weight:700;font-size:64px;line-height:1.4;color:#fff;margin-top:16px">{title}</div>
<div style="font-size:31px;color:{GOLD[4]};margin-top:18px">{sub}</div></div>''',1,tot),1350)
def dstat(n,label,big,unit,body,srct,tot=6):
  """maroon big-number slide"""
  return (dpage(f'''<div style="position:absolute;right:84px;left:84px;top:250px">
<div style="display:flex;align-items:center;gap:20px;direction:ltr;justify-content:flex-end">{dots(False,14)}<b style="font-family:Kufi;font-size:34px;color:{GOLD[3]}">{label}</b></div>
<div dir="ltr" style="font-family:Kufi;font-weight:700;font-size:240px;line-height:1.1;text-align:right;margin-top:40px">{big}</div>
<div style="font-family:Kufi;font-weight:700;font-size:44px;margin-top:6px">{unit}</div>
<div style="font-size:33px;line-height:1.7;color:#F3E6D6;margin-top:36px">{body}</div></div>
<div style="position:absolute;right:84px;left:84px;bottom:125px;font-size:19px;color:{GOLD[4]}">{srct}</div>''',n,tot),1350)
def mythfact(myth,fact,top=520):
  x=f'<svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="{MUTE}" stroke-width="2.2" stroke-linecap="round"><path d="M6 6l12 12M18 6 6 18"/></svg>'
  v=f'<svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="m5 12 5 5 9-10"/></svg>'
  return f'''<div style="position:absolute;right:84px;left:84px;top:{top}px;display:flex;flex-direction:column;gap:26px">
<div style="background:#EFECE8;border-radius:26px;padding:30px 36px;display:flex;gap:26px;align-items:flex-start"><div style="flex:none;width:70px;height:70px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center">{x}</div><div><div style="font-family:Kufi;font-weight:700;font-size:26px;color:{MUTE};letter-spacing:1px">الخرافة</div><div style="font-size:34px;line-height:1.6;color:{MUTE};text-decoration:line-through;text-decoration-color:rgba(118,112,107,.5);margin-top:4px">{myth}</div></div></div>
<div style="background:#fff;border:2px solid {MAR};border-radius:26px;padding:30px 36px;display:flex;gap:26px;align-items:flex-start;box-shadow:0 14px 30px rgba(122,43,46,.08)"><div style="flex:none;width:70px;height:70px;border-radius:50%;background:{MAR};display:flex;align-items:center;justify-content:center">{v}</div><div><div style="font-family:Kufi;font-weight:700;font-size:26px;color:{MAR};letter-spacing:1px">الحقيقة</div><div style="font-family:Kufi;font-weight:500;font-size:34px;line-height:1.6;color:{INK};margin-top:4px">{fact}</div></div></div></div>'''
def timeline(items,top=520):
  rows=''.join(f'''<div style="position:relative;padding:0 70px 34px 0"><i style="position:absolute;right:13px;top:14px;width:18px;height:18px;background:{GOLD[0]};transform:rotate(45deg)"></i>
<div dir="{'rtl' if any('\u0600'<=ch<='\u06ff' for ch in str(y)) else 'ltr'}" style="font-family:Kufi;font-weight:700;font-size:44px;color:{MAR};text-align:right">{y}</div><div style="font-size:30px;line-height:1.55;color:{INK}">{t}</div></div>''' for y,t in items)
  return f'<div style="position:absolute;right:84px;left:84px;top:{top}px"><i style="position:absolute;right:21px;top:20px;bottom:40px;width:2px;background:{GOLD[3]}"></i>{rows}</div>'
def steps(items,top=520):
  rows=''.join(f'''<div style="display:flex;gap:28px;align-items:center;padding:22px 0;border-bottom:1.5px solid {LINE}"><div style="flex:none;width:76px;height:76px;border-radius:22px;background:{MAR};color:#fff;font-family:Kufi;font-weight:700;font-size:38px;display:flex;align-items:center;justify-content:center">{i+1}</div><div><div style="font-family:Kufi;font-weight:700;font-size:33px;color:{INK}">{t}</div><div style="font-size:26px;color:{MUTE};margin-top:4px;line-height:1.5">{d}</div></div></div>''' for i,(t,d) in enumerate(items))
  return f'<div style="position:absolute;right:84px;left:84px;top:{top}px">{rows}</div>'
def dstory(body):
  return (dpage(body,None,0,1920),1920)
def cover_split(kick,big,title,sub,tint=False,tot=6,fs=200):
  """maroon block top with big white text, title below"""
  blk=f'''<div style="position:absolute;left:60px;right:60px;top:200px;height:520px;border-radius:44px;overflow:hidden;background:radial-gradient(120% 100% at 85% 0%,#8E3538 0%,{MAR} 60%,#5E1F22 100%)">
{''.join(f'<i style="position:absolute;left:{-200+i*40}px;bottom:{-260+i*40}px;width:{640-i*80}px;height:{640-i*80}px;border:1.5px solid rgba(230,205,170,.{14-i*2});border-radius:50%"></i>' for i in range(5))}
<div style="position:absolute;right:60px;left:60px;top:70px;text-align:center"><div style="font-size:30px;color:{GOLD[4]}">{kick}</div>
<div style="font-family:Kufi;font-weight:700;font-size:{fs}px;line-height:1.2;color:#fff;white-space:nowrap">{big}</div></div></div>'''
  return (page(f'''{blk}<div style="position:absolute;right:70px;left:70px;top:770px;text-align:center"><div>{dots()}</div>
<div style="font-family:Kufi;font-weight:700;font-size:60px;line-height:1.4;color:{MAR};margin-top:18px">{title}</div>
<div style="font-size:30px;color:{MUTE};margin-top:14px">{sub}</div></div>''',1,tot,1350,tint),1350)
def qcard(n,q,opts):
  o=''.join(f'<div style="flex:1;background:{SOFT};border-radius:18px;padding:16px 10px;text-align:center;font-family:Kufi;font-weight:500;font-size:27px;color:{INK}"><b style="color:{MAR}">{l}</b> {t}</div>' for l,t in zip(['أ','ب','ج'],opts))
  return f'<div style="{CARD};position:relative;padding:30px 34px"><i style="position:absolute;right:0;top:22px;bottom:22px;width:6px;border-radius:6px 0 0 6px;background:{GOLD[0]}"></i><div style="font-family:Kufi;font-weight:700;font-size:33px;line-height:1.5;color:{INK}"><span style="color:{MAR}">س{"٠١٢٣٤٥٦٧٨٩"[n]}.</span> {q}</div><div style="display:flex;gap:14px;margin-top:20px">{o}</div></div>'
def binarqam(boxes,top=520,title='بالأرقام'):
  """samhan-style «بالأرقام» banner + stat boxes. boxes=[(value,label),...] (2-3)"""
  bx=''.join(f'<div style="flex:1;{CARD};position:relative;padding:34px 18px 30px;text-align:center"><i style="position:absolute;left:22px;right:22px;top:0;height:6px;border-radius:0 0 6px 6px;background:{GOLD[0]}"></i><div dir="ltr" style="font-family:Kufi;font-weight:700;font-size:66px;line-height:1.15;color:{MAR}">{v}</div><div style="font-size:26px;line-height:1.5;color:{INK};margin-top:12px">{l}</div></div>' for v,l in boxes)
  return f'''<div style="position:absolute;right:84px;left:84px;top:{top}px"><div style="display:flex;justify-content:center"><div style="background:{MAR};color:#fff;font-family:Kufi;font-weight:700;font-size:34px;padding:12px 44px;border-radius:40px;box-shadow:0 10px 24px rgba(122,43,46,.18)">{title}</div></div>
<div style="display:flex;gap:20px;margin-top:40px">{bx}</div></div>'''
