# Workflow

Vom fertigen Song zum veröffentlichten Video in vier Phasen.

## Phase 0 – Band-Bibel

1. Figuren in [`band/bibel.md`](../band/bibel.md) festlegen.
2. Pro Figur 3–4 Referenzbilder erzeugen (frontal, Profil, Halbtotale, Ganzkörper), bestes Set auswählen und extern ablegen.
3. KI-Kennzeichnung auf allen Profilen prüfen.

## Phase 1 – Musikvideo

1. Song analysieren: Tempo, Songteile mit Zeitmarken → `songs/<song>/struktur.md`.
2. Storyboard schreiben: 20–30 Einstellungen, je 2–4 Takte → `songs/<song>/storyboard.md`.
3. Clips generieren (Image-to-Video mit Referenzbildern), Benennung `shot01.mp4` …
4. Schnitt auf den Takt: volle Fassung 16:9, Hochkant-Clips 9:16, Spotify-Canvas-Loop.

## Phase 2 – Launch

1. YouTube-Premiere des vollen Videos, am selben Tag der erste Kurzclip.
2. Danach 3–4 Kurzclips pro Woche auf TikTok, YouTube Shorts und Facebook Reels.
3. Fester Hook in den ersten zwei Sekunden jedes Clips.

## Phase 3 – Auswerten und ausbauen

1. Nach zwei bis drei Wochen auswerten, welche Clips und Hooks funktioniert haben.
2. Das Format für die weiteren Songs wiederholen.
3. Bei Erfolg: wöchentliche Routine, in der Beitragsentwürfe vorbereitet und nur noch freigegeben werden.

## Neuen Song anlegen

```bash
mkdir -p songs/neuer-song && cp songs/deeper-than-the-fall/README.md songs/neuer-song/README.md
```

Danach `lyrics.md`, `struktur.md`, `storyboard.md` und `social-clips.md` nach dem Muster von „Deeper Than the Fall“ ergänzen und den Song in der Tabelle im Haupt-README eintragen.
