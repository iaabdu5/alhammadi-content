import shutil, os
os.chdir('/home/claude/v3')
from lib4 import *
H='font-family:Kufi;font-weight:700'
SK3=dict()
chip=lambda t: f'<div style="{CARD};padding:22px 20px;text-align:center;font-family:Kufi;font-weight:700;font-size:31px">{t}</div>'
def bigstat(v,unit,label,top):
  return f'''<div style="position:absolute;right:84px;left:84px;top:{top}px;display:flex;align-items:flex-end;gap:34px">
<div dir="ltr" style="{H};font-size:180px;line-height:1.05;color:{MAR}">{v}</div>
<div style="font-size:32px;line-height:1.55;padding-bottom:20px"><b style="font-family:Kufi;font-weight:700">{unit}</b><br><span style="color:{MUTE}">{label}</span></div></div>'''
note=lambda t,top: f'<div style="position:absolute;right:84px;left:84px;top:{top}px;background:rgba(255,255,255,.7);border:1.5px solid {LINE};border-radius:24px;padding:26px 32px;font-size:29px;line-height:1.65">{t}</div>'
row=lambda t,d,v,c=INK: f'<div style="display:flex;align-items:center;justify-content:space-between;gap:20px;padding:22px 30px;border-bottom:1px solid {LINE}"><div><div style="font-family:Kufi;font-weight:700;font-size:31px">{t}</div><div style="font-size:24px;color:{MUTE};margin-top:2px">{d}</div></div><div dir="ltr" style="{H};font-size:42px;color:{c}">{v}</div></div>'
pill=lambda t: f'<div style="display:inline-flex;align-items:center;gap:16px;font-family:Kufi;font-weight:700;font-size:34px;color:{MAR}">{t} {dots(True,14)}</div>'
