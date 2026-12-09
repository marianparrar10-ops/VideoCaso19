from pathlib import Path
import json, subprocess
root=Path(__file__).resolve().parents[1]
manifest=json.loads((root/'src/data/vo-manifest.json').read_text(encoding='utf-8'))
assert len(manifest['scenes'])==5, 'Deben existir exactamente cinco escenas.'
assert manifest['fps']==30 and manifest['width']==1920 and manifest['height']==1080
for i,s in enumerate(manifest['scenes'],1):
    assert (root/'public'/s['file']).exists(), f"Falta audio {s['file']}"
    name=['caso','hechos','causas','controles','cierre'][i-1]
    assert (root/'public/img/scenes'/f'scene-{i:02d}-{name}.png').exists()
assert len(json.loads((root/'src/data/captions.json').read_text(encoding='utf-8'))) >= 10
assert len(list((root/'public/img/scenes').glob('*.png'))) == 5
mp4=root/'out/video-caso-19-preview.mp4'
assert mp4.exists(), 'Falta el MP4 de previsualización.'
duration=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(mp4)],text=True).strip())
assert duration >= 60, f'Duración insuficiente: {duration}'
print('OK: 5 escenas, 30 FPS configurados para Remotion, 5 audios, subtítulos, 5 fondos y MP4 preview.')
print(f'Duración de preview: {duration:.2f} segundos.')
