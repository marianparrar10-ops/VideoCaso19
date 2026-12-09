"""Renderiza una previsualización MP4 autónoma usando FFmpeg.
El proyecto fuente principal está en Remotion (src/). Este script crea un preview
reproducible cuando Remotion/Node no se pueden instalar en el equipo anfitrión.
"""
from pathlib import Path
import subprocess, json, wave, contextlib
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'out'; OUT.mkdir(exist_ok=True)
manifest=json.loads((ROOT/'src/data/vo-manifest.json').read_text(encoding='utf-8'))
scenes=manifest['scenes']
parts=[]
for i,s in enumerate(scenes,1):
    img=ROOT/'public/img/scenes'/f"scene-{i:02d}-{['caso','hechos','causas','controles','cierre'][i-1]}.png"
    wav=ROOT/'public'/s['file']
    with contextlib.closing(wave.open(str(wav),'rb')) as wf:
        params=wf.getparams()
    dur=s['durationInFrames']/30
    part=OUT/f'part-{i:02d}.mp4'
    fade_out=max(0,dur-0.45)
    vf=("scale=960:540:flags=fast_bilinear,fps=10,"
        f"fade=t=in:st=0:d=0.35,fade=t=out:st={fade_out:.3f}:d=0.35,format=yuv420p")
    cmd=['ffmpeg','-y','-loop','1','-framerate','30','-i',str(img),'-t',f'{dur:.3f}','-vf',vf,'-r','10','-an','-c:v','mpeg4','-q:v','5',str(part)]
    subprocess.run(cmd,check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    parts.append(part)
# concat video parts without re-encoding
concat_file=OUT/'video_parts.txt'
concat_file.write_text("\n".join(f"file '{p.as_posix()}'" for p in parts)+"\n",encoding='utf-8')
raw_video=OUT/'picture.mp4'
subprocess.run(['ffmpeg','-y','-f','concat','-safe','0','-i',str(concat_file),'-c','copy',str(raw_video)],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
# audio concat: voice segment then 1.35 s silence for each scene
silence=OUT/'silence.wav'
with contextlib.closing(wave.open(str(ROOT/'public/audio/vo/S01.wav'),'rb')) as wf:
    params=wf.getparams()
with wave.open(str(silence),'wb') as wf:
    wf.setnchannels(params.nchannels);wf.setsampwidth(params.sampwidth);wf.setframerate(params.framerate)
    wf.writeframes(b'\x00'*(int(params.framerate*1.35)*params.nchannels*params.sampwidth))
audio_entries=[]
for i,s in enumerate(scenes,1):
    audio_entries.append(ROOT/'public'/s['file'])
    audio_entries.append(silence)
audio_list=OUT/'audio_parts.txt'
audio_list.write_text("\n".join(f"file '{p.as_posix()}'" for p in audio_entries)+"\n",encoding='utf-8')
voice=OUT/'voice-track.wav'
subprocess.run(['ffmpeg','-y','-f','concat','-safe','0','-i',str(audio_list),'-c:a','pcm_s16le',str(voice)],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
# Mix narration with original ambient music, burn synchronized subtitles.
final=OUT/'video-caso-19-preview.mp4'
srt=(ROOT/'public/captions.srt').as_posix().replace(':','\\:').replace("'","\\'")
style="FontName=Lato,FontSize=17,PrimaryColour=&H00FFFFFF,OutlineColour=&H00101010,BackColour=&H99050C10,BorderStyle=3,Outline=1,Shadow=0,MarginL=140,MarginR=140,MarginV=48,Alignment=2"
filter_complex=f"[0:a]volume=1.0[voice];[1:a]volume=0.16[music];[voice][music]amix=inputs=2:duration=first:dropout_transition=2,alimiter=limit=0.95[a]"
cmd=['ffmpeg','-y','-i',str(raw_video),'-i',str(voice),'-i',str(ROOT/'public/audio/music/ambient-original.wav'),'-filter_complex',filter_complex,'-map','0:v:0','-map','[a]','-vf',f"subtitles='{srt}':force_style='{style}'",'-c:v','libx264','-preset','ultrafast','-crf','26','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',str(final)]
subprocess.run(cmd,check=True)
print(final)
