# video-marque-rok

Reel vertical 9:16 de 14 s pour RÖK (maroquinerie & pièces vintage Y2K) : « Ooops… ».
Lou dort, Mia l'appelle à 3h07 : le sac en cuir RÖK est en ligne, une seule pièce.

## Fichiers
- `ROK_reel_Ooops_v3_9x16.mp4` : version actuelle (contours encre, aplats nets, brillances strass).
- `ROK_reel_Ooops_v2_9x16.mp4` : découpage en 4 séquences (appel en pop-up).
- `ROK_reel_Ooops_9x16.mp4` : première version, 6 plans.
- `ROK_brief_DA.md` : brief de direction artistique (palette, découpage, prompts pour outils d'IA vidéo).
- `ROK_sources/` : de quoi refaire le rendu.
  - `index.html` : l'animation (canvas), version v3. `versions/` garde les v1 et v2.
  - `render.js` : rendu image par image avec Playwright.
  - `audio2.py` : bande-son (v2/v3) ; `audio.py` : celle de la v1.

## Refaire le rendu
Prérequis : Node avec Playwright et Chromium, Python 3 avec numpy, ffmpeg.

```bash
cd ROK_sources
python3 audio2.py                 # écrit audio.wav
node render.js full               # écrit frames/0000.jpg … (420 images, 30 i/s)
ffmpeg -framerate 30 -i frames/%04d.jpg -i audio.wav \
  -c:v libx264 -pix_fmt yuv420p -crf 17 -c:a aac -b:a 192k -shortest \
  -movflags +faststart ../ROK_reel_Ooops_v3_9x16.mp4
```

Aperçu de quelques instants : `node render.js preview 1.0 5.5 9.9` (images dans `prev/`).
