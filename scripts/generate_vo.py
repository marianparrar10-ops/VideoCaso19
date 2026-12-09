"""Genera voces neurales en español colombiano con Edge TTS.

Requisitos: pip install edge-tts y ffmpeg instalado en el sistema.
El prototipo incluye voces WAV de respaldo sin conexión. Este script las sustituye
por voz neural y actualiza src/data/vo-manifest.json al ejecutarse con internet.
"""
import asyncio, json, subprocess
from pathlib import Path
import edge_tts

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "public" / "audio" / "vo"
MANIFEST = ROOT / "src" / "data" / "vo-manifest.json"
VOICE = "es-CO-SalomeNeural"
SEGMENTS = [
    ("S01", "Caso diecinueve: caída por una baldosa de piso técnico mal encajada en un centro de datos. Durante una inspección del cableado subterráneo, una abertura sin protección se convirtió en un peligro para el equipo. ¿Qué falló y cómo se pudo prevenir?"),
    ("S02", "Mientras inspeccionaba el cableado bajo el piso elevado, un técnico dejó parcialmente levantada una baldosa. No instaló conos ni barreras para advertir a los demás. Otro ingeniero retrocedió, pisó el borde inestable y hundió la pierna en un hueco de cuarenta centímetros. El resultado fue un esguince grave de rodilla."),
    ("S03", "La causa inmediata fue la baldosa abierta e inestable, junto con la ausencia de señalización y aislamiento del área. Al aplicar los cinco porqués, debemos investigar por qué quedó abierta, por qué no se delimitó, por qué el compañero no recibió aviso, qué procedimiento debía controlar la tarea y quién debía verificar el cierre. Como causas básicas por confirmar se consideran fallas de planificación, coordinación, procedimiento, capacitación o supervisión. La investigación debe comprobar cada hipótesis con evidencias y entrevistas."),
    ("S04", "La primera acción es detener el trabajo, aislar el hueco, prestar primeros auxilios y gestionar la valoración médica. Para prevenir otro evento, se debe proteger físicamente toda abertura con barreras o cubiertas resistentes, aplicar un procedimiento de apertura y cierre del piso técnico, instalar señalización visible, controlar el acceso y comunicar la tarea al equipo. El supervisor verifica el cierre y registra la inspección. El responsable de mantenimiento asegura el panel, y el responsable de seguridad y salud hace seguimiento. El calzado de seguridad complementa, pero nunca reemplaza estos controles."),
    ("S05", "Una baldosa levantada no es un detalle menor: es una abertura peligrosa. La prevención exige delimitar, comunicar, asegurar y verificar antes de permitir el paso. La Resolución mil cuatrocientos uno de dos mil siete orienta la investigación de incidentes y accidentes, y la Ley mil quinientos sesenta y dos de dos mil doce fortalece el Sistema General de Riesgos Laborales. En tecnología, cuidar a las personas también protege la continuidad del servicio. SST: primero la vida."),
]

async def main():
    OUT.mkdir(parents=True, exist_ok=True)
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    for sid, text in SEGMENTS:
        mp3 = OUT / f"{sid}.mp3"
        wav = OUT / f"{sid}.wav"
        await edge_tts.Communicate(text, VOICE, rate="+4%", volume="+0%", pitch="+0Hz").save(str(mp3))
        subprocess.run(["ffmpeg", "-y", "-i", str(mp3), "-ac", "2", "-ar", "48000", str(wav)], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        seconds = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(wav)], text=True).strip())
        entry = next(s for s in data["scenes"] if s["id"] == sid)
        entry["durationMs"] = round(seconds * 1000)
        entry["durationInFrames"] = int((seconds + 1.35) * 30 + 0.999)
        print(f"{sid}: voz neural lista, {seconds:.1f} s")
    MANIFEST.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print("Manifiesto actualizado. Revisa captions.json y vuelve a renderizar si cambió la duración.")

if __name__ == "__main__":
    asyncio.run(main())
