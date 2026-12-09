# Caso 19 SST TI — Proyecto Remotion

Video educativo sobre la caída de un ingeniero al pisar el borde inestable de una baldosa de piso técnico parcialmente levantada y sin señalización en un datacenter.

## Contenido del proyecto

- 5 escenas modulares Remotion en `src/scenes/`.
- Composición `VideoFinal`, 1920x1080, 30 FPS.
- Duración aproximada del timeline: 139 segundos (supera el mínimo de 60 segundos).
- Composición fuente Remotion: 1920 × 1080 a 30 FPS.
- Preview MP4 incluido: 960 × 540 a 10 FPS para que pueda revisarse sin render pesado; no es el entregable técnico final de 30 FPS.
- Narración por escenas en `public/audio/vo/`.
- Música ambiental original creada para este proyecto en `public/audio/music/`.
- Subtítulos sincronizados en `src/data/captions.json` y `public/captions.srt`.
- Fondos gráficos locales del datacenter y del análisis en `public/img/scenes/`.
- Script de generación de voz neural `scripts/generate_vo.py`.
- Script de previsualización de emergencia con FFmpeg `scripts/render_preview.py`.

## Importante sobre el audio incluido

Este entorno de preparación no tuvo conexión a los repositorios de paquetes, por lo que no fue posible instalar Remotion ni descargar Edge TTS aquí. Para no dejar el proyecto mudo, se incluyó una narración de respaldo en español latino generada localmente con eSpeak, junto con música instrumental original. **Esa voz de respaldo no es neural.**

La guía del SENA exige voz neural. Para sustituir el respaldo por voz neural colombiana, en un equipo con internet:

```powershell
python -m pip install edge-tts
python scripts/generate_vo.py
```

El script usa la voz `es-CO-SalomeNeural`, actualiza los WAV y el manifiesto. Si la duración cambia, revisa y reajusta los tiempos de subtítulos en `src/data/captions.json` y `public/captions.srt`.

## Abrir el proyecto en Windows

1. Instala Node.js LTS y Git.
2. Descomprime la carpeta `video-caso-19`.
3. Abre esa carpeta con Visual Studio Code.
4. Abre Terminal > New Terminal.
5. Ejecuta:

```powershell
npm install
npx remotion skills add
```

6. Copia la Skill maestra entregada por tu instructor como:

`.agents/skills/remotion-creative-cinema-studio/SKILL.md`

No se incluye una Skill inventada: debes copiar la versión oficial suministrada en tu actividad.

7. Verifica tipos y abre Remotion Studio:

```powershell
npm run check
npm run dev
```

8. En Remotion Studio selecciona `VideoFinal` y comprueba audio, escenas y subtítulos.
9. Cuando esté aprobado, renderiza el MP4 desde Remotion:

```powershell
npm run render
```

El archivo final se guardará en `out/video-caso-19.mp4`.

## Previsualización MP4 incluida

El archivo `out/video-caso-19-preview.mp4` es una previsualización audiovisual ya generada con FFmpeg usando los mismos fondos, narración de respaldo, música y subtítulos. Está en 960 × 540 y 10 FPS para reducir el tiempo de generación. **No es un render ejecutado por Remotion ni reemplaza el MP4 final solicitado a 1920 × 1080 y 30 FPS.** Para cumplir la instrucción técnica, abre y renderiza el proyecto con Remotion siguiendo los pasos anteriores.

Si FFmpeg está instalado, puedes regenerar el preview con:

```powershell
python scripts/render_preview.py
```

## Criterio del análisis del caso

### Hechos confirmados por el enunciado
- Inspección de cableado subterráneo en sala de servidores.
- Una baldosa del piso técnico quedó parcialmente levantada.
- No se colocaron conos de señalización.
- Otro ingeniero pisó el borde inestable, hundió la pierna en un hueco de 40 cm y sufrió un esguince grave de rodilla.

### Causas inmediatas
- Abertura del piso técnico parcialmente expuesta e inestable.
- Ausencia de señalización y aislamiento del área.
- Tránsito/retroceso de una persona hacia el borde expuesto.

### Causas básicas a investigar (no presentadas como hechos probados)
- Procedimiento de apertura/cierre del piso técnico insuficiente o no aplicado.
- Coordinación y comunicación insuficientes durante la inspección.
- Falta de verificación del cierre y de control de acceso.
- Necesidad de revisar capacitación, planificación y supervisión.

### Jerarquía de controles
1. Eliminación: cerrar, asegurar o retirar el panel que crea la abertura; no dejar el paso expuesto.
2. Ingeniería: barreras rígidas, cubiertas resistentes y sistema de fijación de paneles.
3. Administrativos: procedimiento, delimitación, conos, control de acceso, comunicación y lista de verificación antes de reabrir el área.
4. EPP: calzado de seguridad apropiado como complemento, nunca sustituto de controles superiores.

### Respuesta e investigación
Detener la tarea, aislar la zona, activar primeros auxilios y valoración médica, reportar e investigar. El análisis debe corroborar hipótesis mediante entrevistas, inspección, fotografías, procedimientos y registros, conforme al enfoque de investigación de la Resolución 1401 de 2007 y el marco general de la Ley 1562 de 2012.

## Antes de entregar

- La narración incluida es de respaldo y debe reemplazarse por Edge TTS para cumplir la voz neural.
- Revisa subtítulos luego de regenerar voz.
- Renderiza el MP4 final desde Remotion.
- Reproduce el video completo, comprueba duración, volumen, subtítulos y zonas seguras.
- Sube a YouTube como público o no listado; comparte el enlace en WhatsApp y comenta al menos cinco videos de compañeros, según la guía.
