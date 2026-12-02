# Postproducción de voz «Tomas Locutor» (pipeline estándar)

Cadena DSP determinista (ffmpeg) que se aplica al audio de edge-tts
(`es-AR-TomasNeural`) ANTES de la mezcla por secciones. Decisión del usuario
(2026-12-01): es la voz por defecto del proyecto.

```bash
ffmpeg -y -i sN.mp3 -af \
  "equalizer=f=180:t=q:w=1:g=2,\
equalizer=f=2800:t=q:w=1.2:g=1.5,\
highpass=f=70,\
acompressor=threshold=-18dB:ratio=2.5:attack=15:release=200:makeup=3,\
alimiter=limit=0.95" \
  -b:a 128k sN_locutor.mp3
```

- `equalizer 180 Hz +2 dB` — cuerpo cálido (quita el tono "de cartel").
- `equalizer 2,8 kHz +1,5 dB` — presencia de locución.
- `highpass 70 Hz` — corte de rumble.
- `acompressor` — dinámica pareja y sostenida (estilo radio), +3 dB de makeup.
- `alimiter 0.95` — techo anti-saturación.

Aplicar por sección (sN) antes de calcular la mezcla; los delays y el mux
no cambian. Nota: la prosodia no cambia (es del motor), solo cuerpo y
presencia. Si el usuario pide más/menos cuerpo, ajustar la ganancia del
equalizador de 180 Hz.
