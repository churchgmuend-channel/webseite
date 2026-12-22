# Quellen der Webseite CHURCH. Gmünd

- `predigten.py`: Liste der Message-Reihen (slug, Titel, Untertitel, Monat, Bild, Videos als (YouTube-ID, Titel, Dauer)). Neue Reihen oben einfügen.
- `gen.py`: erzeugt `index.html`. Aufruf im Ordner der Webseite: `python3 quelle/gen.py`
- Termine stehen nicht hier, sondern in `app.js` (Liste `TERMINE`) und `links/app.js` (gleiche Liste). Vergangene Termine verschwinden von selbst.
- Bilder liegen in `img/` (Webseite) und `links/img/` (Linktree).
