from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, os, json, subprocess, wave, numpy as np, re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
W,H=1920,1080
IMG=ROOT/'public/img/scenes'; IMG.mkdir(parents=True,exist_ok=True)
FONT_B='/usr/share/fonts/truetype/lato/Lato-Bold.ttf'
FONT_R='/usr/share/fonts/truetype/lato/Lato-Regular.ttf'
FONT_H='/usr/share/fonts/truetype/lato/Lato-Heavy.ttf'
def font(sz,bold=False):
    p=FONT_B if bold else FONT_R
    if bold and os.path.exists(FONT_H): p=FONT_H
    return ImageFont.truetype(p,sz)
def gradient(c1=(8,17,29), c2=(13,55,47)):
    im=Image.new('RGB',(W,H)); px=im.load()
    for y in range(H):
        t=y/(H-1)
        for x in range(W):
            glow=max(0,1-math.sqrt(((x/W-.78)*1.3)**2+((y/H-.35)*1.8)**2))*.10
            px[x,y]=tuple(int(c1[i]*(1-t)+c2[i]*t+glow*255) for i in range(3))
    return im

def draw_server_room(d, dim=True):
    # back wall and racks
    for i,x in enumerate([1110,1325,1540,1755]):
        d.rounded_rectangle((x,170,x+155,805),radius=14,fill=(16,31,42),outline=(49,91,82),width=4)
        d.rounded_rectangle((x+15,190,x+140,785),radius=8,fill=(7,15,24),outline=(35,65,65),width=2)
        for yy in range(220,760,76):
            d.rounded_rectangle((x+25,yy,x+130,yy+58),radius=5,fill=(20,38,47),outline=(48,83,76),width=2)
            for k in range(6):
                xx=x+35+k*15
                col=(64,220,143) if (k+i+yy//76)%3 else (238,166,68)
                d.ellipse((xx,yy+12,xx+6,yy+18),fill=col)
            d.line((x+30,yy+39,x+125,yy+39),fill=(41,70,70),width=2)
    # floor grid / perspective
    for yy in range(810,1050,42):
        d.line((770,yy,1900,yy),fill=(37,80,77),width=2)
    for xx in range(820,1940,105):
        d.line((1300,805,xx,1080),fill=(32,74,71),width=2)
    # ambient lights
    for i in range(28):
        x=980+(i*137)%900; y=110+(i*73)%610
        d.ellipse((x,y,x+5,y+5),fill=(74,193,132))

def base():
    im=gradient(); d=ImageDraw.Draw(im,'RGBA')
    draw_server_room(d)
    # left translucent panel
    d.rounded_rectangle((70,70,990,900),radius=34,fill=(4,15,25,205),outline=(63,160,115,130),width=2)
    # top line and branding
    d.rounded_rectangle((105,105,250,116),radius=5,fill=(60,210,138))
    d.text((105,145),'SST DIGITAL  /  SEGURIDAD EN ENTORNOS TI',font=font(24,True),fill=(159,235,190))
    return im

def title_block(d, eyebrow, title, subtitle=None):
    d.text((110,220),eyebrow.upper(),font=font(22,True),fill=(255,178,77))
    # multiline wrap based on max width
    words=title.split(); lines=[]; cur=''
    for w in words:
        test=(cur+' '+w).strip()
        if d.textbbox((0,0),test,font=font(61,True))[2] > 790 and cur:
            lines.append(cur); cur=w
        else: cur=test
    if cur: lines.append(cur)
    y=285
    for line in lines:
        d.text((105,y),line,font=font(61,True),fill=(245,250,247),stroke_width=1,stroke_fill=(15,45,39))
        y+=76
    if subtitle:
        d.multiline_text((112,y+24),subtitle,font=font(28),fill=(194,216,207),spacing=12)

def pill(d,xy,text,fill=(29,117,79,255),fg=(248,255,250,255),size=23):
    x,y=xy; f=font(size,True); bb=d.textbbox((0,0),text,font=f); w=bb[2]+42; h=bb[3]-bb[1]+26
    d.rounded_rectangle((x,y,x+w,y+h),radius=h//2,fill=fill,outline=(104,205,149,255),width=2)
    d.text((x+21,y+9),text,font=f,fill=fg)
    return w,h

# Scene 1
im=base(); d=ImageDraw.Draw(im,'RGBA')
title_block(d,'CASO 19 · ACCIDENTE DE TRABAJO','Una baldosa abierta,\nun riesgo crítico','Caída en piso técnico de un centro de datos')
pill(d,(112,640),'HUECO DE 40 CM',fill=(153,65,31,245),size=26)
pill(d,(112,710),'ESGUINCE GRAVE DE RODILLA',fill=(29,117,79,245),size=21)
d.text((112,810),'¿Qué falló y cómo se pudo prevenir?',font=font(32,True),fill=(255,194,93))
im.save(IMG/'scene-01-caso.png')

# Scene 2: tile opening
im=base(); d=ImageDraw.Draw(im,'RGBA')
title_block(d,'ESCENA 02 · RELATO DE LOS HECHOS','La zona quedó sin\nprotección','Inspección de cableado bajo el piso elevado')
# overlay floor-plan hazard graphic at right-bottom over racks
# raised floor tiles in perspective
d.polygon([(1030,700),(1840,700),(1910,1000),(880,1000)],fill=(31,57,62,255),outline=(97,153,131,255))
for x in range(1040,1900,130): d.line((x,700,x-100,1000),fill=(78,122,109,255),width=3)
for y in [755,825,895,965]: d.line((960,y,1890,y),fill=(78,122,109,255),width=3)
# open hole
hole=[(1295,760),(1518,760),(1450,920),(1220,920)]
d.polygon(hole,fill=(2,7,12,255),outline=(255,160,55,255))
for i in range(5):
    d.line((1250+i*38,785,1390+i*18,890),fill=(37,82,95,255),width=7)
# displaced tile to right
p=[(1528,748),(1760,748),(1700,830),(1465,830)]
d.polygon(p,fill=(101,131,126,255),outline=(215,232,219,255),width=5)
d.line((1542,764,1735,764),fill=(190,212,202,255),width=4)
# warning halo / marker
for r in [72,56,40]: d.ellipse((1400-r,750-r,1400+r,750+r),outline=(255,169,66,210),width=5)
d.text((1450,656),'SIN CONOS NI BARRERAS',font=font(25,True),fill=(255,185,89))
# small sequential fact card
pill(d,(112,655),'1 · BALDOSA LEVANTADA',fill=(153,65,31,245),size=20)
pill(d,(112,720),'2 · SIN SEÑALIZACIÓN',fill=(153,65,31,245),size=20)
pill(d,(112,785),'3 · CAÍDA Y LESIÓN',fill=(153,65,31,245),size=20)
im.save(IMG/'scene-02-hechos.png')

# Scene 3: causal analysis
im=gradient((7,16,28),(13,47,43)); d=ImageDraw.Draw(im,'RGBA'); draw_server_room(d)
d.rounded_rectangle((70,65,1850,900),radius=34,fill=(4,15,25,218),outline=(63,160,115,150),width=2)
d.text((110,100),'SST DIGITAL  /  INVESTIGACIÓN',font=font(23,True),fill=(159,235,190))
d.text((110,160),'ANÁLISIS DE CAUSAS',font=font(24,True),fill=(255,178,77))
d.text((110,208),'Los cinco porqués',font=font(58,True),fill=(245,250,247))
qs=[
('01','¿Por qué cayó?','Pisó el borde de una baldosa inestable.'),
('02','¿Por qué estaba inestable?','El panel quedó parcialmente levantado.'),
('03','¿Por qué no lo evitó?','El área no fue aislada ni señalizada.'),
('04','¿Qué control faltó?','Procedimiento y coordinación de la tarea.'),
('05','¿Qué debe investigarse?','Planificación, capacitación y supervisión.')]
for i,(n,q,a) in enumerate(qs):
    x=110+i*350; y=350
    d.rounded_rectangle((x,y,x+320,y+300),radius=22,fill=(18,52,51,240),outline=(57,167,115,255),width=3)
    d.ellipse((x+22,y+20,x+78,y+76),fill=(44,159,103,255))
    d.text((x+39,y+29),n,font=font(22,True),fill=(255,255,255))
    d.multiline_text((x+22,y+103),q,font=font(24,True),fill=(248,250,248),spacing=6)
    # wrap answer
    words=a.split(); lines=[]; cur=''
    for w in words:
        t=(cur+' '+w).strip()
        if d.textbbox((0,0),t,font=font(18))[2]>275 and cur: lines.append(cur);cur=w
        else:cur=t
    if cur:lines.append(cur)
    d.multiline_text((x+22,y+180),'\n'.join(lines),font=font(18),fill=(191,216,204),spacing=7)
d.rounded_rectangle((110,710,895,820),radius=18,fill=(116,55,35,230),outline=(240,150,70,255),width=2)
d.text((140,730),'CAUSAS INMEDIATAS',font=font(24,True),fill=(255,194,101))
d.text((140,770),'Panel abierto · sin aislamiento · borde inestable',font=font(19),fill=(255,239,218))
d.rounded_rectangle((930,710,1780,820),radius=18,fill=(20,83,61,230),outline=(74,190,125,255),width=2)
d.text((960,730),'CAUSAS BÁSICAS POR CONFIRMAR',font=font(24,True),fill=(157,235,190))
d.text((960,770),'Procedimiento · coordinación · supervisión',font=font(19),fill=(222,243,230))
im.save(IMG/'scene-03-causas.png')

# Scene 4 controls
im=gradient((7,16,28),(13,51,43)); d=ImageDraw.Draw(im,'RGBA'); draw_server_room(d)
d.rounded_rectangle((70,65,1850,900),radius=34,fill=(4,15,25,215),outline=(63,160,115,150),width=2)
d.text((110,100),'SST DIGITAL  /  PLAN DE ACCIÓN',font=font(23,True),fill=(159,235,190))
d.text((110,160),'CONTROLES PARA EVITAR OTRA CAÍDA',font=font(24,True),fill=(255,178,77))
d.text((110,210),'Primero asegurar. Después continuar.',font=font(50,True),fill=(245,250,247))
controls=[
('01','ELIMINACIÓN','Cerrar y asegurar el panel. Retirar el riesgo antes de reabrir el paso.',''),
('02','INGENIERÍA','Barreras físicas y cubiertas resistentes para toda abertura.',''),
('03','ADMINISTRATIVOS','Procedimiento, conos, control de acceso, comunicación y checklist.',''),
('04','EPP','Calzado adecuado como complemento, nunca como sustituto.','')]
cols=[(50,155,100,255),(37,128,90,255),(35,101,86,255),(61,81,87,255)]
for i,(n,head,desc,_) in enumerate(controls):
    x=110+i*430; y=360
    d.rounded_rectangle((x,y,x+390,y+285),radius=25,fill=(16,42,47,245),outline=cols[i],width=4)
    d.rounded_rectangle((x+24,y+22,x+90,y+88),radius=18,fill=cols[i])
    d.text((x+39,y+39),n,font=font(25,True),fill=(255,255,255))
    d.text((x+24,y+116),head,font=font(25,True),fill=(245,250,247))
    words=desc.split(); lines=[]; cur=''
    for w in words:
        t=(cur+' '+w).strip()
        if d.textbbox((0,0),t,font=font(19))[2]>335 and cur: lines.append(cur);cur=w
        else:cur=t
    if cur: lines.append(cur)
    d.multiline_text((x+24,y+165),'\n'.join(lines),font=font(19),fill=(192,218,205),spacing=9)
d.text((112,720),'RESPONSABLES',font=font(22,True),fill=(255,188,89))
d.text((112,760),'Técnico · Supervisor · Mantenimiento · Responsable del SG-SST',font=font(26,True),fill=(245,250,247))
im.save(IMG/'scene-04-controles.png')

# Scene 5 closing
im=gradient((5,15,24),(13,65,48)); d=ImageDraw.Draw(im,'RGBA'); draw_server_room(d)
# dark vignette panel
layer=Image.new('RGBA',(W,H),(0,0,0,0)); ld=ImageDraw.Draw(layer)
ld.rounded_rectangle((130,75,1790,900),radius=42,fill=(4,18,23,210),outline=(80,194,130,190),width=3)
im=Image.alpha_composite(im.convert('RGBA'),layer); d=ImageDraw.Draw(im,'RGBA')
# emblem
cx,cy=960,310
d.ellipse((cx-115,cy-115,cx+115,cy+115),fill=(29,125,78,255),outline=(150,238,185,255),width=7)
d.polygon([(cx,cy-75),(cx+66,cy-46),(cx+55,cy+35),(cx,cy+83),(cx-55,cy+35),(cx-66,cy-46)],fill=(8,49,37,255),outline=(218,249,226,255))
d.line((cx-35,cy+4,cx-8,cy+32,cx+42,cy-29),fill=(242,255,246,255),width=15)
d.text((650,480),'PRIMERO LA VIDA.',font=font(72,True),fill=(248,255,250))
d.text((470,580),'Delimitar · Comunicar · Asegurar · Verificar',font=font(35,True),fill=(159,235,190))
d.text((405,690),'Res. 1401 de 2007  ·  Ley 1562 de 2012',font=font(29),fill=(223,238,229))
d.text((590,770),'SST DIGITAL  |  CASO 19',font=font(26,True),fill=(255,190,87))
im.convert('RGB').save(IMG/'scene-05-cierre.png')

# audio music original ambient synth - 24kHz, duration computed from voice lengths plus scene holds
voice_files=[ROOT/'public/audio/vo'/f'S0{i}.wav' for i in range(1,6)]
def probe(p): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','default=nw=1:nk=1',str(p)],text=True).strip())
durations=[probe(p) for p in voice_files]
# Manifest timings
manifest=[]
for i,dur in enumerate(durations,1):
    manifest.append({'id':f'S0{i}','file':f'audio/vo/S0{i}.wav','durationMs':round(dur*1000),'durationInFrames':int(math.ceil((dur+1.35)*30)),'caption':None})
(ROOT/'src/data/vo-manifest.json').write_text(json.dumps({'fps':30,'width':1920,'height':1080,'scenes':manifest},ensure_ascii=False,indent=2),encoding='utf-8')

# Music: original atmospheric pad with soft pulse, 24kHz mono/stereo 135sec
sr=24000; total=sum(durations)+len(durations)*1.35+4; n=int(sr*total)
t=np.arange(n)/sr
# gentle chordal bed, slow evolving layers; generated original
sig=(0.12*np.sin(2*np.pi*110*t)+0.08*np.sin(2*np.pi*164.81*t+0.5*np.sin(2*np.pi*.07*t))+0.06*np.sin(2*np.pi*220*t+0.3*np.sin(2*np.pi*.05*t)))
# subtle soft pulses every 2 sec
pulse=(0.5+0.5*np.sin(2*np.pi*.5*t))**5
sig += 0.025*pulse*np.sin(2*np.pi*55*t)
fade=np.minimum(1,t/3)*np.minimum(1,(total-t)/4)
sig=np.clip(sig*fade, -0.3,0.3)
stereo=np.column_stack([sig,sig])
# save float wav
import soundfile as sf
sf.write(ROOT/'public/audio/music/ambient-original.wav',stereo,sr,subtype='PCM_16')
# subtitles per scene by splitting spoken text into chunks, approximate proportional timing to word count
narr={}
for line in (ROOT/'scripts/narration.txt').read_text(encoding='utf-8').splitlines():
    k,v=line.split('|',1); narr[k]=v
captions=[]; global_s=0.0
for i,dur in enumerate(durations,1):
    sid=f'S0{i}'; words=narr[sid].split(); chunks=[]; cur=[]
    max_words=10 if i in [1,2,5] else 11
    for wd in words:
        cur.append(wd)
        if len(cur)>=max_words:
            chunks.append(' '.join(cur));cur=[]
    if cur: chunks.append(' '.join(cur))
    weights=[len(c.split()) for c in chunks]; totalw=sum(weights); local=0.0
    for c,w in zip(chunks,weights):
        span=dur*w/totalw
        captions.append({'scene':sid,'text':c,'startMs':round((global_s+local)*1000),'endMs':round((global_s+local+span)*1000)})
        local+=span
    global_s += dur+1.35
(ROOT/'src/data/captions.json').write_text(json.dumps(captions,ensure_ascii=False,indent=2),encoding='utf-8')
def srt_time(s):
    ms=int(round(s*1000)); h=ms//3600000;ms%=3600000;m=ms//60000;ms%=60000;sec=ms//1000;ms%=1000
    return f'{h:02}:{m:02}:{sec:02},{ms:03}'
lines=[]
for idx,c in enumerate(captions,1):
    lines += [str(idx),f"{srt_time(c['startMs']/1000)} --> {srt_time(c['endMs']/1000)}",c['text'],'']
(ROOT/'public/captions.srt').write_text('\n'.join(lines),encoding='utf-8')
print(json.dumps({'voiceDurations':durations,'totalVoice':sum(durations),'totalTimeline':total,'sceneFrames':[m['durationInFrames'] for m in manifest]},indent=2))
