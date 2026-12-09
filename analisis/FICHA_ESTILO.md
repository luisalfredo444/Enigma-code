# Ficha de estilo — análisis de 6 videos de referencia

Todo lo que aparece aquí está medido sobre los archivos (ffprobe, PySceneDetect, ORB/affine para zoom, análisis de píxeles para subtítulos, Whisper `small` para la voz, EBU R128 para el volumen). Donde algo no se pudo medir, lo digo.

## 0. Datos técnicos de las referencias

| Ref | Archivo original | Duración | Resolución | Formato | fps | Cortes | Plano promedio | Voz |
|---|---|---|---|---|---|---|---|---|
| ref1 | aba25873…9bz4zgdgcqfz | 15.04 s | 720×1280 | 9:16 | 24 | 0 | 15.04 s (plano único) | sin narración (risas) |
| ref2 | aada3e36…yr4vafxfnke7 | 18.97 s | 720×1280 | 9:16 | 30 | 2 | 6.32 s | sin narración (risas) |
| ref3 | 87fddf5f…32wsl9sla0ou | 66.94 s | 720×1280 | 9:16 | 30 | 41 | 1.59 s | canción en francés + anuncio en voz (58–67 s) |
| ref4 | d36901e8…2es89204c0s9 | 73.07 s | 720×1280 | 9:16 | 30 | 23 | 3.04 s (mediana 2.83) | narración en español (MX) |
| ref5 | 1e211ebb…l0ya4qf5c4kj | 84.73 s | 576×1024 | 9:16 | 30 | 23 | 3.53 s (mediana 3.47) | narración en español (MX) |
| ref6 | eaef6c07…7gx9ddy67y8a | 25.03 s | 720×1280 | 9:16 | 30 | 1 | 12.51 s | diálogo de personajes (inglés) |

Los 6 videos tienen el volumen integrado igual: **−14.1 a −14.3 LUFS** (normalización tipo plataforma).

## ⚠️ Hallazgo principal: no es un solo estilo

Los 6 videos se dividen en **dos familias** con sistemas de edición distintos:

- **Familia A — "Sketch animado con IA, sin narración"** (ref1, ref2, ref3, ref6): un clip generado con IA (imagen→video), casi sin cortes, sin subtítulos, el humor va en la imagen y en los efectos de sonido. Es contenido generado, no edición.
- **Familia B — "Negocios que…" narrado con monito** (ref4, ref5): voz en off que explica una idea de negocio, un personaje de caricatura recurrente (monito blanco con ropa negra y cadena de oro), una ilustración nueva cada ~3 s y **subtítulo de una sola palabra a la vez** en el centro. Aquí sí hay un sistema de edición claro y medible.

La ficha detallada de abajo es de la **Familia B**, que es la que tiene reglas de edición aplicables a cualquier video. La Familia A va resumida al final.

---

## FAMILIA B — "Negocios que…" (ref4 y ref5)

### B1. Estructura (medida con la transcripción)

| Parte | ref4 | ref5 | Regla |
|---|---|---|---|
| Gancho | 0.00–3.30 s: "Negocios que no parecen rentables pero dejan un chingo de dinero." | 0.00–6.20 s: "Negocios para diciembre que te pueden hacer fucking millonario, parte seis, vender canastas navideñas." | La voz empieza en **0.00 s** (sin silencio). Frase fórmula: **"Negocios [que/para]… + promesa de dinero exagerada"** con palabra fuerte (chingo / fucking). Personaje con fajos de billetes en pantalla. |
| Problema/contexto | 3.3–21.7 s | 6.7–15.0 s | Quién tiene la necesidad. |
| Mecánica | 21.7–47 s | 15.5–53 s | Cómo funciona, paso a paso, en frases cortas. |
| Dinero | 57–72 s: "te estás embolsando entre 6.000 y 8.000 dólares limpios mensuales" | 45–55 s: "una empresa te compra veinte, cincuenta o cien" | Cifra concreta al final. |
| Cierre (CTA) | 67.4–72.0 s: "Mándale este vídeo a tu compa para no perder la racha." | 74.1–84.2 s: "Guarda este video… sígueme, porque en la parte 7 viene otro negocio…" | CTA hablado, sin gráfico. Termina con el personaje mirando a cámara. El video acaba **0.4–1.0 s** después de la última palabra (ref5 0.44 s, ref4 0.96 s) sin subtítulo. |

### B2. Ritmo

- Plano promedio: **3.04 s** (ref4) y **3.53 s** (ref5). Mediana 2.8–3.5 s. Mínimo 0.7–1.0 s, máximo 6.4–7.1 s.
- Planos más largos al inicio (ref4: primer plano 7.07 s incluyendo la transición) y ritmo estable después; **no hay aceleración final**.
- Un plano nuevo por cada idea/frase: el cambio de imagen cae en el inicio de la frase siguiente.
- Velocidad de voz: **3.1 palabras/s** (ref4 3.14, ref5 3.08). Duración media de palabra 0.29 s (mediana 0.25 s).
- Silencios recortados: el hueco más largo entre palabras es **0.40 s** (ref4) y **0.54 s** (ref5). Ningún silencio de más de 0.3 s a −40 dB en todo el video.

### B3. Imagen y movimiento

- Cada plano es una **ilustración generada con IA** estilo cómic con contorno negro, animada levemente (imagen→video: gestos, billetes volando, parpadeo). El personaje principal aparece en casi todos los planos.
- **ref4 (cámara fija):** 20 de 24 planos tienen escala 1.000 y desplazamiento 0 px (medido). Un solo plano con zoom in fuerte (52.07 s: +20 % en 4.1 s ≈ +5 %/s).
- **ref5 (Ken Burns):** casi todos los planos tienen **zoom out lento**: entre −1.2 %/s y −5.4 %/s (escala final 0.85–0.96), con deriva de 20–75 px. Algunos con zoom in suave (+1.0 a +3.0 %/s). → el movimiento de cámara **cambia entre canales**, no es regla fija.
- Sin sacudidas ni reencuadres.

### B4. Transiciones

- **Corte seco** en todos los cambios de plano, salvo uno.
- ref4: **una sola transición** "zoom + desenfoque de movimiento" de **0.23 s** (7 fotogramas) en **3.30 s**, justo al terminar la frase gancho. ref5 no la tiene.

### B5. Subtítulos (regla clave del estilo)

Comunes a ref4 y ref5:
- **Una sola palabra en pantalla a la vez**, sincronizada con la voz (cambia en el inicio de cada palabra).
- **Centrado horizontal** (centro x = 360/720 y 282–287/576).
- Altura de las mayúsculas ≈ **4 % del alto del video**.
- La puntuación se conserva cuando el texto está en minúsculas (ref5: "millonario.", "canastas,").
- Sin caja de fondo, sin emojis.

| Parámetro | ref4 | ref5 |
|---|---|---|
| Posición vertical (centro del texto) | y ≈ 735/1280 = **57 %** del alto | y ≈ 515/1024 = **50 %** del alto |
| Altura del texto | 40–55 px (≈ 3.5–4.3 %) | 37–48 px (≈ 3.6–4.7 %) |
| Letra | Sans **condensada, negra (heavy), cursiva, estilo cómic**, MAYÚSCULAS | **Serif negrita** (tipo Noto Serif Bold), minúsculas normales |
| Fuente libre más parecida | **Bangers** (alternativa: Anton Italic) | **Noto Serif Bold** |
| Colores de relleno | rota por palabra: blanco `#FFFFFF`, amarillo `#F5FF36`, verde `#5CFF2B`, cian `#2EFFE8` | amarillo fijo `#EDE946` |
| Reparto de colores (226 palabras) | blanco ~46 %, cian ~18 %, amarillo ~16 %, verde ~12 % (8 % sin clasificar). No sigue el significado: parece aleatorio. | — |
| Contorno | negro grueso ≈ **5 px** + sombra negra desplazada abajo-derecha ≈ 3 px | oscuro fino ≈ 1.5–2 px + sombra suave |
| Animación de entrada | **3 fotogramas (0.10 s)**: aparece con desenfoque horizontal y ligera escala → nítido | aparece de golpe (1.ª palabra con un "pop" de ~2 fotogramas); el resto sin animación |

### B6. Textos y gráficos

- No hay títulos, flechas, barras de progreso ni stickers añadidos en edición. Todo texto extra (letreros "BURGER PALACE", "PRECIO DE MAYOREO", "CANASTAS NAVIDEÑAS") viene **dentro de la ilustración generada**.
- Marca: el personaje lleva su logo en un medallón ("fersd negocios" en ref4, "$" en ref5). No hay marca de agua superpuesta.

### B7. Color

- Ilustración saturada de cómic; los fondos varían por escena. Constantes medidas: el personaje es blanco `#FFFFFF` con ropa negra y detalles dorado `#E9AA38` / `#F1D032`. Los colores de subtítulo están arriba.
- No detecté filtro ni gradación añadida en edición (es el color de la imagen generada).

### B8. Audio

- Voz en off masculina, español mexicano coloquial, muy comprimida: rango de sonoridad (LRA) **3.0 LU** (ref4) y **0.8 LU** (ref5). Volumen final **−14 LUFS**.
- Música de fondo: **sí en ref5** (en el espectrograma se ve una base continua de graves y tonos constantes; nivel ≈ 10 dB por debajo de la voz: voz −16.4 dBFS, final sin voz −27.4 dBFS). **En ref4 casi no hay**: el final sin voz está en −39.4 dBFS (≈ 23 dB por debajo).
- Efectos de sonido: no se distinguen en el espectrograma ni en la transcripción. **No los puedo confirmar.**

### B9. REGLA FIJA vs. DEPENDE DEL CONTENIDO

**Regla fija (siempre igual):**
1. 9:16, 30 fps, salida a −14 LUFS.
2. La voz empieza en 0.00 s; silencios internos ≤ 0.4–0.5 s.
3. Subtítulo de **una palabra**, centrado, ≈ 4 % del alto, contorno negro, sin caja.
4. Un plano/ilustración nueva cada **~3 s** (2.8–3.5 s de mediana), corte seco en el inicio de frase.
5. Personaje recurrente en casi todos los planos; texto de la escena dentro de la imagen.
6. Estructura: gancho "Negocios que…" (3–6 s) → problema → mecánica → cifra de dinero → CTA hablado (guardar / mandar / seguir). Final 0.4–1.0 s después de la última palabra.

**Depende del canal/contenido (elegir una variante):**
- Variante **ref4**: subtítulo Bangers en MAYÚSCULAS, colores que rotan, entrada con desenfoque de 0.1 s, a 57 % del alto; cámara fija; transición de zoom solo después del gancho; casi sin música.
- Variante **ref5**: subtítulo Noto Serif Bold amarillo, al 50 % del alto; zoom out lento en cada plano (−1 a −5 %/s); música de fondo ~10 dB por debajo.
- El texto, las ilustraciones, el personaje, la cifra y el CTA concreto.

---

## FAMILIA A — Sketch animado con IA (ref1, ref2, ref3, ref6), resumen

| | ref1 | ref2 | ref3 | ref6 |
|---|---|---|---|---|
| Estilo visual | caricatura 2D (oficina: jefe/gerente/empleado) | monitos de palo 2D (lluvia vs. sol) | 3D tipo Pixar (paraguas en la lluvia) | 3D/arcilla + cámara en primera persona |
| Cortes | 0 | 2 (6.1 s / 10 s / 2.9 s) | 41 (plano 1.59 s; ráfaga de planos de 0.13–0.37 s en 13–15 s) | 1 |
| Subtítulos | no | no | solo en el anuncio final (palabra a palabra, blanco, ~70 % del alto) | no |
| Audio | risas/efectos | risas | canción con letra (francés) | diálogo en inglés |
| Cierre | gag visual | remate con un plano de "reacción" (personaje riéndose en un podcast, marca "Sticky Boy") | anuncio de Higgsfield (Black Friday 65 %) | vuelve al plano inicial (bucle) |
| Marca de agua | no | "STICKY BOY" centrada abajo | no | "@ZUNI.HR" centrada abajo, muy tenue |

En esta familia el estilo lo da la **generación** (Higgsfield/Kling/Veo), no la edición: casi no hay nada que editar más allá de pegar el clip, poner la marca de agua y normalizar a −14 LUFS.

---

## Lo que falta o no se pudo medir

- **Fuentes exactas**: no se pueden identificar con certeza. Propongo **Bangers** (ref4) y **Noto Serif Bold** (ref5), ambas libres (Google Fonts).
- **Música**: no identifiqué la pista de ref5. Alternativa: una base lo-fi/trap suave de librería sin derechos (tienes acceso a Epidemic Sound en el entorno).
- **Efectos de sonido**: no detectados; no los incluyo como regla.
- **Voz**: suena a voz sintética o muy procesada, pero no lo puedo confirmar con medidas. Si tu video no trae voz, se puede generar con ElevenLabs.
- **Ilustraciones** del personaje: si tu video no trae imágenes propias, habría que generarlas (Higgsfield: imagen + imagen→video corto). Elegiré el modelo más barato cuando lleguemos a ese paso.

## Archivos generados

- `analisis/out/refN/frames_1s/` — 1 fotograma por segundo
- `analisis/out/refN/frames_cuts/` — 1 fotograma en cada corte
- `analisis/out/refN/cuts.json` — tiempos de corte y duración de cada plano
- `analisis/out/refN/words.json` y `transcript.txt` — transcripción palabra por palabra con tiempos
- `analisis/out/refN/sheet_*.jpg` — hojas de contacto
- `analisis/scripts/` — scripts usados (prep.py, transcribe.py, motion.py)
