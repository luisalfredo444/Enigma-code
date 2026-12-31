---
name: short-mascota
description: Crea un Short vertical para el canal Enigma con el formato "mascota + palabra a palabra" (la mascota detective en cada escena estilo cómic, cortes cada ~3 s, voz en off y subtítulos de una palabra en verde/amarillo neón). Úsala cuando pidan un Short/Reel/TikTok de Enigma "con la mascota", "estilo cartoon" o "como el de las Bermudas".
---

# Short con mascota — canal Enigma

Formato: 60–80 s, 1080x1920, ~20–25 escenas ilustradas (contorno grueso, colores planos)
donde siempre aparece la mascota, voz en off grave y una sola palabra en pantalla a la vez.

## Recursos fijos
- Mascota: `mascota/detective-enigma.png` (cabeza blanca redonda, cejas gruesas, fedora
  marrón con cinta morada, gabardina morada con botones dorados, colgante "?" dorado,
  zapatillas moradas). En Higgsfield su job de referencia es
  `bd6326f7-a096-4ad7-9291-8ee4672e7feb`; si no está disponible, súbela con
  `media_upload` + `media_confirm` y usa ese media_id.
- Voz: ElevenLabs, voz "Damián" (`BPwS5yO6aXvwg8auqNwS`), modelo `eleven_v4`, 1 toma.
- Montaje: `python3 tools/mascota_short.py proyectos/<tema>/proyecto.json`
- Ejemplo completo: `proyectos/bermudas/`.
- Música y whoosh (Epidemic Sound vía Higgsfield, no se suben al repo; van en `audio/`):
  - `audio/musica-detective.mp3` ← `download_sound_effect` de
    `epidemic_sound:35846e6d-e5bf-4548-9219-bb2db60de71f` ("Funny Orchestra, Curious, Mysterious", bucle 24 s).
  - `audio/whoosh.mp3` ← `epidemic_sound:ef3da4c3-b32a-4d99-a58a-8c167e50c4f9`.
  - Alternativa más oscura (usada en brindis-short): `audio/musica-misterio.mp3` ←
    `epidemic_sound:63101e88-53b8-4e53-a859-c77b4d3ba227` ("Cinematic Underscore, Pulse, Dark, Mysterious", bucle 16 s).
  - Calidad: genera las imágenes con `resolution: "2k"` (nano_banana_2) para que el zoom no se vea borroso.
  - Para otro ambiente usa `search_sound_effects` (p. ej. "dark suspense loop") y descarga
    solo lo que uses (cada descarga consume cupo). El entorno debe permitir `pdn.epidemicsound.com`.

## Pasos
1. **Guion** (150–190 palabras ≈ 70 s), en español, con hechos verificables:
   - Gancho en la 1.ª frase (qué es el misterio y por qué engancha).
   - 2–3 casos concretos con fecha/nombre/cifra.
   - Teorías populares en ráfaga.
   - "Pero aquí viene el giro" + la explicación real o el dato que lo complica.
   - Pregunta final + "Sígueme para más enigmas."
   - Una frase por línea. Para la voz, escribe números en letras ("mil novecientos
     cuarenta y cinco"); en subtítulos se pueden mostrar en cifras (campo `spoken`).
2. **Escenas**: 1 imagen por cada 3–4 s (≈22). Genera con Higgsfield
   `generate_image_batch`, modelo `nano_banana_2`, `aspect_ratio: "9:16"`,
   `use_unlim: false`, `medias: [{role: "image_references", value: <id mascota>}]`.
   Prompt base (añade la escena al final):
   > Vertical 9:16 cartoon illustration in bold thick black outlines and flat clean colors,
   > modern internet comic style, detailed background. The main character is EXACTLY the
   > cartoon mascot from the reference image (round white head, big black eyebrows, dark
   > brown fedora with purple band, long purple trench coat with gold buttons, gold
   > question-mark pendant, purple sneakers), shown large in the frame. Scene: the mascot is
   > <acción + lugar + expresión exagerada>. No text, no captions, no logos.
   Cada escena: la mascota HACIENDO algo que ilustre la frase (señalar, asustarse, leer con
   lupa…), con expresión exagerada. Coste ≈1,5 créditos/imagen.
3. **Voz**: `creative_generate_speech` con el guion completo (párrafos = pausas). No repitas
   la llamada si falla por "busy": espera y reintenta en otro turno.
4. **Descarga** voz e imágenes a `proyectos/<tema>/` (`sc/01.png`…). El entorno debe
   permitir `elevenlabsusercontent.com` y `d8j0ntlcm91z4.cloudfront.net`.
5. **proyecto.json**: `voice`, `out`, `music`, `music_volume` (0.5 por defecto), `whoosh`, `keywords` (palabras en amarillo, en minúscula sin
   puntuación) y `lines` = cada frase del guion en orden, con `text`, `spoken` opcional e
   `images` (las escenas que la cubren; varias se reparten su tiempo).
6. **Monta** con el script (cada plano alterna zoom de entrada/salida y paneos, con golpe
   de zoom al cortar y balanceo suave; la música se agacha sola bajo la voz y suena un
   whoosh en cada corte). Comprueba el alineado (frases ↔ pausas) imprimiendo
   `align_lines` si dudas, y revisa fotogramas antes de entregar.
6b. **Versión animada ("que la mascota tenga vida")**: anima cada escena con Higgsfield
   `generate_video_batch`, modelo `grok_video_v15_lite`, `resolution: "720p"`, `duration: 6`,
   `aspect_ratio: "9:16"`, `medias: [{role: "start_image", value: <job_id de la imagen>}]`
   (~6 créditos por clip). Prompt: "2D cartoon animation keeping the exact same flat comic
   art style, colors and character design. <acción concreta de la mascota y del fondo>.
   Camera static. No text." Descarga los mp4 a `proyectos/<tema>/clips/` y ponlos en
   `images` del proyecto (el script acepta .mp4: recorta, ralentiza hasta 1.5x y congela el
   último fotograma si la frase es más larga). **NO uses los clips compartidos
   `proyectos/comun/clips/giro.mp4` ni `despedida.mp4`**: YouTube elegía su fotograma
   ("VIENE ?" sobre fondo morado) como miniatura de todos los Shorts, el canal parecía el
   mismo video repetido y las vistas cayeron. En la línea del giro usa una imagen del propio
   tema (p. ej. la escena de la revelación) y cierra con la última escena del tema.
   **Miniatura única para YouTube**: la cuenta no está verificada, así que `thumbnailUrl`
   da error 422. En su lugar crea `miniatura.jpg` (1080x1920, una escena del tema distinta
   a las de otros videos + texto grande del gancho con Inter-ExtraBold y contorno negro) y
   súbela a YouTube en una versión `-yt.mp4` con esa imagen encima durante el primer
   segundo (`overlay=0:0:enable='lt(t,1)'`). Así YouTube puede tomar ese cuadro y el
   usuario puede elegirlo en Editar → Miniatura. Facebook y TikTok usan el video normal.
7. **Publicar** (solo si lo piden): Blotato → `blotato_create_presigned_upload_url`, PUT del
   mp4 (`database.blotato.io` permitido), `blotato_create_post` en la cuenta de YouTube
   "Enigma Plus" con título + #shorts, `containsSyntheticMedia: true`,
   `isMadeForKids: false`. Confirma cuenta y privacidad con el usuario.
