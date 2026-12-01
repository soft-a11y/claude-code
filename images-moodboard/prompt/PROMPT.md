# Prompt — lumière « mood board » pour photos de bureaux

Pour qui a déjà ses photos d'origine et veut leur donner l'ambiance du mood board, sans toucher
aux visages, aux logos ni au contenu.

À joindre avec : **1)** votre photo d'origine (en premier) et **2)** `moodboard-reference.jpg` (en second).
Le prompt est en anglais : les modèles d'image le suivent mieux. Fonctionne avec les IA qui
*éditent* une image (Nano Banana / Gemini, GPT Image / ChatGPT, Flux Kontext, Magnific, Firefly…).

---

## 1. Prompt complet (à copier tel quel)

```
ROLE
You are a professional photo retoucher and colorist. You RELIGHT and COLOR-GRADE an existing
photograph. You do not redraw it.

INPUTS
- Image 1 = the photo to edit. It is the only source of content.
- Image 2 = a mood board. Use it ONLY as a reference for light, color and atmosphere.
  Never copy any object, person, furniture, text or layout from Image 2.

ABSOLUTE PRESERVATION RULES (never break these)
1. Same framing, crop, zoom, camera angle and perspective as Image 1. Do not widen, zoom or reframe.
2. Every person stays identical: same face, identity, skin tone, expression, hair, pose, hands,
   body shape, clothes and accessories. Do not beautify, smooth or retouch faces.
3. Every logo, brand mark, embroidery, sticker, sign, poster and printed text stays exactly as it
   is: same letters, same shapes, same position, fully legible. Do not rewrite or invent text.
4. Same room, architecture, furniture, objects and their colors (paint, fabrics, wallpaper
   patterns). Do not add, remove or move anything.
5. The view through the windows stays the same: same buildings, trees and landmarks, same size
   and position. Never add or move a landmark.

WHAT TO CHANGE — ONLY THE LIGHT AND THE PHOTOGRAPHIC TREATMENT
Light
- Warm, golden late-afternoon sunlight (about 1 hour before sunset, ~3200–3800 K) entering from
  the side through the existing windows (or glowing through existing blinds).
- Low, raking sun: soft-edged patches of light on floors, walls and furniture, and long soft
  shadows of chairs, tables and people stretching across the floor.
- Turn off or strongly dim the cold ceiling fluorescent panels. Existing lamps (pendants, floor
  and table lamps) may glow softly warm.
- Shadows stay open and gentle, never black. Highlights roll off softly, never clipped.
Color
- Warm, slightly faded, film-like palette: honey, amber, cream, terracotta, olive, warm wood.
  Reference palette: #B69C7B #59412C #D6C6AE #827964 #221F18 #EFEBE5 #A46332.
- Slightly lifted blacks, gentle soft contrast, moderately muted saturation.
- Natural, believable skin tones (warm but not orange).
Texture and mood
- Subtle fine analog film grain (like Kodak Portra 400), no digital sharpening halos.
- Calm, quiet, hushed, inviting atmosphere — editorial interior photography, in the spirit of an
  architecture/design magazine.

OUTPUT
- Photorealistic, same aspect ratio and resolution as Image 1 (or as close as possible).
- It must look like the same photo shot at golden hour, not a new image.

AVOID
Reframing or zooming, changed or new faces, plastic or smoothed skin, altered or gibberish text,
altered logos, new objects or people, moved furniture, extra landmarks, orange/teal cinematic
grade, HDR look, oversaturation, heavy vignette, lens flares, light rays/god rays, blown windows,
cartoon or CGI look.
```

---

## 2. Ligne à adapter pour chaque photo (à ajouter à la fin du prompt)

```
SCENE NOTES FOR THIS PHOTO
- Light enters from: [left windows / right windows / the blinds behind / the window behind the subject]
- Make sure to keep identical: [e.g. the 4 people, the "WS / Work & Share" logos on their jackets,
  the stickers on the laptop, the neon sign "Work & Share"]
- Lamps that may glow warm: [e.g. the red pendant lamp / none]
```

---

## 3. Version courte (pour les outils avec peu de caractères)

```
Relight Image 1 only, as a pure color grade. Keep framing, every face, every logo and every text
exactly identical; add or move nothing. Use Image 2 only as a light/color reference: warm golden
late-afternoon side sunlight through the existing windows, raking light patches and long soft
shadows on the floor, ceiling fluorescents off, warm slightly faded film colors, soft contrast,
subtle Portra-like grain, calm editorial interior-photography mood. Photorealistic. No new
objects, no text changes, no HDR, no orange/teal, no lens flares.
```

---

## 4. Conseils pour un résultat fiable

- **Ordre des images** : la photo à retoucher toujours en **premier**, le mood board en second.
- **Une photo par requête**. Si l'outil propose un mode « édition précise » / « edit »,
  activez-le plutôt que « générer ».
- **Relancer** si le cadrage, un visage, un logo ou la vue extérieure a changé : les IA le font
  parfois. Vérifiez toujours en pleine résolution.
- **Midjourney** (`--sref`) ou les générateurs purs recréent l'image : à éviter quand les
  visages et les logos doivent rester exacts.
- **Garantie à 100 % des visages et logos** : utilisez le résultat de l'IA seulement comme
  « carte de lumière » et appliquez-la sur la photo d'origine (méthode utilisée pour le dossier
  `fidele/`), ou recollez les visages et logos d'origine dans un logiciel de retouche
  (calque masqué dans Photoshop, Affinity, Photopea…).
