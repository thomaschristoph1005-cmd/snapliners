# Bildwelt

Jeder Prompt beginnt mit demselben Stil-Block, damit alle Clips wie aus einem Film aussehen. Rost-Orange steht für die Gegenwart, kaltes Cyan für Erinnerung.

| Element | Festlegung |
| --- | --- |
| Gegenwart | Rost `#8B3A1A`, Messing `#B08D57`, Staub `#C9B79C`, Ruß `#1C1A17`, Licht aus Natriumdampflampen (orange) |
| Erinnerung | Cyan `#4F8A8B`, Grau-Blau `#2E3B44`, weiches Gegenlicht, leichte Überbelichtung |
| Kamera | 35-mm-Anamorphot, langsame Fahrten, viel Staub und Dampf in der Luft, Filmkorn |
| Format | Rohclips in 16:9 generieren, Bildmitte freihalten, damit Hochkant-Schnitte funktionieren |
| Tabu | Gräser, Blumen, saubere Flächen, Neonfarben, lachende Gesichter |

## Stil-Block

Vor jeden Bild-Prompt setzen:

```
cinematic film still, dark industrial steampunk, arid desert, abandoned railway workshop, rust and brass, sodium-vapor orange light, dust and steam in the air, 35mm anamorphic lens, film grain, muted desaturated colors, deep shadows, high contrast, gritty, melancholic
```

## Erinnerungs-Block

Statt des Stil-Blocks bei Szenen in Cyan:

```
cinematic film still, faded memory, cold cyan and grey-blue tones, soft backlight, slight overexposure, dust particles, shallow depth of field, 35mm anamorphic, film grain, melancholic
```

## Negativ-Prompt

Wo das Tool einen anbietet:

```
bright colors, neon, clean surfaces, smiling, cartoon, anime, text, watermark, extra fingers, deformed hands
```
