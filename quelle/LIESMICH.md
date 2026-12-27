# Quellen der Webseite CHURCH. Gmünd

- `predigten.py`: Liste der Message-Reihen (slug, Titel, Untertitel, Monat, Bild, Videos als (YouTube-ID, Titel, Dauer)). Neue Reihen oben einfügen.
- `gen.py`: erzeugt `index.html`. Aufruf im Ordner der Webseite: `python3 quelle/gen.py`
- Termine stehen nicht hier, sondern in `app.js` (Liste `TERMINE`) und `links/app.js` (gleiche Liste, gleiche `AUSFALL` und `ANKER`). Vergangene Termine verschwinden von selbst.
- Normale Good News Fridays (jeden Freitag 19:30) und Sundays im Zwei-Wochen-Takt ab `ANKER` erzeugt die Seite selbst. In `TERMINE` nur besondere Abende, Events und abweichende Sundays eintragen. Ein Eintrag am Freitagabend ersetzt den normalen GNF. Ausfälle in `AUSFALL`.
- Anzeige: oben „Als Nächstes“ (nächster Freitag, nächster Sunday, nächstes Event in sechs Wochen), darunter auf der Webseite „Weitere Termine“ zum Aufklappen. Der Linktree zeigt nur „Als Nächstes“.
- Bilder liegen in `img/` (Webseite) und `links/img/` (Linktree).
