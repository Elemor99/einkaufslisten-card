<img src="docs/icon.png" width="96" align="right" alt="Icon">

# 🛒 Einkaufsliste für Home Assistant

🇬🇧 **English?** → [README in English](README.en.md)

**Die Familien-Einkaufsliste direkt im Dashboard.** Mehrere Geschäfte, Kategorien, Rezepte und Live-Sync auf allen Handys. Hinter jedem Artikel steht, wer ihn eingetragen hat. Gekauftes wird abgehakt und bleibt als „schon mal gekauft“ stehen – beim nächsten Mal ist es mit einem Tipp wieder drauf.

Ein Klick öffnet es direkt in deinem Home Assistant: [![In HACS öffnen](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=misterm2310&repository=einkaufslisten-card&category=integration) [![Integration hinzufügen](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=einkaufsliste) [![Downloads](https://img.shields.io/github/downloads/misterm2310/einkaufslisten-card/total?label=Downloads)](https://github.com/misterm2310/einkaufslisten-card/releases)

> ✅ **Offiziell in HACS** (seit 04.11.2026): einfach in HACS nach **Einkaufsliste** suchen, kein eigenes Repository mehr nötig. 🎉

![Vorschau – Einkaufsliste hell und dunkel](docs/screenshot.png)

<details><summary>🛒 Laden-Modus ansehen</summary>

![Laden-Modus](docs/screenshot-laden.png)

</details>

---


- **Mehrere Geschäfte** mit eigenem Reiter, im Laden springt die Liste von selbst zum richtigen.
- **Für die ganze Familie**, live auf allen Handys, ohne Admin-Rechte.
- **Schnell eintragen** mit Vorschlägen, Mengen („3 milch“), Fotos und Barcodes.
- **Rezepte** mit Koch-Modus, Essensplan und Zutaten per Tipp auf die Liste.
- **Laden-Modus** mit großen Zeilen – und 📱 **Offline-App**, die auch ohne Netz geht.
- **Alexa**, 🥫 Grocy, 🏷️ Angebote, ⚠️ Rückruf-Warnung, 🤖 KI-Kochideen und vieles mehr.
- Deutsch & Englisch, alles bleibt **lokal** in Home Assistant.

<details><summary>📋 Alle Funktionen im Detail</summary>

| Funktion | So klappt's |
|---|---|
| **Mehrere Geschäfte** | Jedes Geschäft hat oben seinen Reiter. Bist du laut Standort in einem Laden, springt die Liste dorthin. |
| **Kategorien** | Obst & Gemüse, TK-Ware … Die Liste rät die Kategorie selbst („Joghurt“ → Kühlregal). |
| **Für die ganze Familie** | Jeder mit HA-Benutzer macht mit, ohne Admin-Rechte. Live auf allen Handys. |
| **Nichts geht verloren** | Abgehaktes rutscht nach unten zu „Erledigt“. Kreis antippen = wieder drauf. |
| **Für wen & wer** | *Käse (für Oma)* – und klein darunter, wer es eingetragen hat. |
| **Schnell eintragen** | „3 milch“ oder „500 g mehl“ – Menge und Name werden erkannt, eine Eingabe ist immer ein Produkt. Vorschläge übernehmen alles vom letzten Mal. Schon nach **1–2 Buchstaben** kommen auch Vorschläge aus einer eingebauten Liste mit ~1400 gängigen Produkten (mit Kategorie, nur deutsch). |
| **Rezepte** | Zutaten per Tipp auf die Liste, für x Personen umgerechnet. Mit Koch-Modus, Fotos, Teilen und Import (auch Links und US-Maße). Auf der Liste hat jedes Rezept seine eigene Farbe (schmaler Streifen rechts); im Editor gibt es Spitznamen für Zutaten und Zwischenspeichern. **Essensplan** **:** jedes Rezept lässt sich auf „Wunsch“ oder „Diese Woche“ stellen; oben stehen die geplanten, dazu „Alle Zutaten auf die Liste“ (zeigt jedes eingeplante Rezept nacheinander mit Personenzahl und Zutaten zum Abwählen). |
| **Barcodes** | Scannen in der HA-App oder mit der Handykamera in der Offline-App: zu Hause eintragen, im Laden abhaken. |
| **„War aus!“** | ⇄ am Artikel: nächstes Mal wieder hier oder gleich in ein anderes Geschäft. Die Liste merkt sich, was oft fehlt. |
| **Offline-App** | Die komplette Karte als App fürs Handy, öffnet auch ohne Netz. Änderungen werden nachgeschickt. |
| **Gar-Zeiten** | Spickzettel nach Gerät: Herd, Backofen, Heißluftfritteuse. |
| **Aufräumen** | Einmal pro Woche wird Altes **abgehakt**, gelöscht wird nichts. An/Aus, Tag und Uhrzeit direkt in der Karte (⚙️ → Aufräumen). |
| **Listenansicht** | Selbst bestimmen, was beim Artikel steht (Menge, Notizen, wer, wann, Foto, Stern …) – Standard für alle in ⚙️, **pro Person** ganz unten mit „Ansicht“ (ohne PIN). Beides sind **Aufklapper** (Schriftgröße · Oben & beim Eintragen · Beim Artikel), immer nur einer ist offen. |
| **Leiste oben** | Auf jeder Seite: verbunden / wartet / offline, Sofort-Sperren (mit PIN) und die Version. |
| **PIN** | Das Zahnrad (Einstellungen) nur mit PIN – die Liste bleibt für alle offen. |
| **Seitenleiste** | Auf Wunsch ein eigener Eintrag links in der Seitenleiste (die Liste auf der ganzen Seite, ohne eigenes Dashboard). Standardmäßig **aus**: Geräte & Dienste → Einkaufsliste → Konfigurieren → „In der Seitenleiste anzeigen“. |
| **Teilweise gekauft** | Nur 2 von 3 bekommen? Artikel lange drücken → **Teilweise** → „2x“. Das Gekaufte zählt wie abgehakt, der Rest bleibt offen („1x“). |
| **Mengen-Check** | Bei ungewöhnlich viel („30 Milch“, „300 Eier“) fragt die Karte kurz „Wirklich 30?“ – mit „Zuletzt waren es 2x“, wenn sie es weiß. |
| **Rezept-Sterne** | Jeder vergibt eigene 1–5 Sterne pro Rezept, angezeigt wird der Durchschnitt (z. B. ★★★★☆ 4,3). Der ⭐-Knopf neben der Suche sortiert nach **Familienliebling**. |
| **Statistik** | Einstellungen → Daten → Statistik: meistgekaufte Artikel, Einkäufe je Geschäft (mit 🧾 Protokoll in €), Person und Monat. |
| **Gast-Link** | Ein Link mit PIN für Nachbarn oder Babysitter, ohne HA-Konto: nur die offene Liste sehen und abhaken, höchstens 24 Stunden. |
| 📸 **Text aus Foto** | Einkaufszettel oder Kassenbon fotografieren, die Karte liest den Text direkt auf dem Gerät (Handschrift klappt nur mit Glück – Text vorher korrigierbar). Überschriften wie „Aldi:“ im Zettel ordnen Artikel dem Geschäft zu, beim Bon kannst du bei mehreren Beträgen den richtigen antippen. **Foto – ein Knopf für alles** (im Rezept-Editor oben rechts bei „Eingaben“ und bei „Rezept vorschlagen“): Die Karte schaut selbst, ob Text auf dem Bild steht. Ohne Text (z. B. ein Kuchenfoto) wird es gleich das Rezept-Foto. Steht Text drauf, fragst du nach: **„Rezept lesen“** oder **„Foto vom Gericht“**. Rezept lesen geht so: eine oder mehrere Kochbuch-Seiten abfotografieren – Name, Zutaten und Schritte werden vorgeschlagen, die Fotos kommen ans Rezept. Dazu: Gesundheits-Ampel (auch als Sensor `sensor.einkaufsliste_gesundheit`), Fehler-Protokoll, Produkte zusammenführen. **Zweispaltige Rezeptkarten** (z. B. aus TikTok) liest die Karte spaltenweise: erst Titel, dann links und rechts getrennt; „Aufbewahrung“, „Tipp“ & Co. kommen nicht in die Zutaten, ein **Thermomix-Block** nur auf Nachfrage (ab 2.76.28). **🤖 KI liest das Foto:** Ist „KI-Kochen“ an (und der Datenschutz aus), fragt die Karte, ob die KI das Foto lesen soll – genauer, auch bei Handschrift. Dafür braucht dein KI-Anbieter in Home Assistant eine „KI-Aufgabe“ (`ai_task`), die Bilder versteht; das Foto geht dann an diesen Anbieter. Die KI füllt auch Portionen und Dauer, wenn sie leer sind. **Datenschutz:** Dabei geht das ganze Foto an deinen KI-Anbieter (nur auf deinen Wunsch; es liegt kurz im Medien-Ordner von Home Assistant und wird danach gelöscht); bei „Datenschutz an“ geht nichts raus. Klappt es nicht, liest die Karte selbst. |
| 🌍 **Deutsch & Englisch** | Die Karte spricht die Sprache von Home Assistant. |

Leere Eingabefelder zeigen ein Beispiel (bei der Menge passend zum Produkt, z. B. „2 L“), und die Anleitungen gibt es in Hell und Dunkel (wie die Karte). Dazu viele Kleinigkeiten: Fotos pro Produkt, Spitznamen („Tempos“ = Taschentücher), gelernte Tippfehler, Eigenmarken beim Scannen, Doppelt-Finder, Verlauf, Sicherung, Maskottchen und mehr.

**Mit Alexa:** „Alexa, setz Milch auf die Einkaufsliste“ – und die Milch steht auf *dieser* Liste (siehe ⚙️ Einstellungen → „Alexa & andere Listen“).

</details>

---

## Installation

1. **HACS** öffnen (ab Home Assistant 2026.11: **Einstellungen → Marketplace**) und nach **Einkaufsliste** suchen. Oder oben einfach auf „In HACS öffnen“ tippen.
2. **Herunterladen**, danach **Home Assistant neu starten**.
3. **Einstellungen → Geräte & Dienste → Integration hinzufügen → Einkaufsliste** → Absenden, fertig. 🎉 (Aufräum-Tag und Uhrzeit stellst du später in der Karte ein: ⚙️ → Aufräumen.)
4. Dashboard → **Bearbeiten → Karte hinzufügen → Einkaufsliste**.

```yaml
type: custom:einkaufsliste-card
```

> Eine Ressource musst du **nicht** von Hand eintragen, das macht die Integration selbst.
> Sieht die Karte nach einem Update komisch aus? In der App einmal nach unten ziehen oder im Browser Strg+F5.

<details><summary>Plan B: Taucht die Einkaufsliste bei dir noch nicht auf? (als benutzerdefiniertes Repository)</summary>

In HACS oben rechts **⋮ → Benutzerdefinierte Repositories** öffnen, `https://github.com/misterm2310/einkaufslisten-card` eintragen, Typ **Integration**, **Hinzufügen**. Danach weiter mit Schritt 1.
</details>

<details><summary>Ohne HACS (von Hand)</summary>

Den Ordner `custom_components/einkaufsliste` nach `/config/custom_components/einkaufsliste` kopieren und Home Assistant neu starten.
</details>

---

## So wird's benutzt

<details><summary>Eintragen, abhaken, wischen, Laden-Modus, Öffnungszeiten, Filialen und Rezepte – <i>aufklappen</i></summary>

**Eintragen:** Name tippen, grüner Haken ✔. Die Knöpfe darunter: Menge · Eigene Notiz · Für · Foto (am Handy: Kamera · Galerie · Einfügen · Foto suchen – die Kamera öffnet sich über https direkt in der Karte; in der HA-App über die lokale http-Adresse geht gleich die Galerie auf. Am PC: Fenster zum Reinziehen, **Strg + V** (z. B. Screenshot aus dem Prospekt) oder Auswählen) · ⭐ alle Favoriten auf die Liste (Produkt beim Bearbeiten mit „Favorit“ markieren; was schon draufsteht, kommt nicht doppelt) · alles leeren. Geschäft und Kategorie sind meist schon richtig ausgewählt. Ein Geschäft fehlt? In der Auswahl **„Neues Geschäft …“** – nur den Namen tippen, den Rest später in Einstellungen. Bekannte Ketten (Aldi, Lidl, Rewe, Edeka, dm, Rossmann …) bekommen dabei gleich ihre Logo-Farbe; in Einstellungen → Geschäfte geht das schon beim Tippen, und eine selbst gewählte Farbe bleibt.

## Offline-App

<details><summary>Die ganze Karte als App aufs Handy – öffnet auch ohne Netz – <i>aufklappen</i></summary>

Die **komplette Karte** als eigene App auf dem Startbildschirm – mit Rezepten, Koch-Modus, Gar-Zeiten, Einstellungen und Kamera-Scanner. Sie öffnet auch **ohne Netz** mit dem letzten Stand.

1. Die Adresse kopieren: in **⚙️ → App & Info → Offline-App** oder in der **Anleitung** (Knopf „📖 Anleitung“ ganz unten) – so kommen auch alle ohne Zahnrad dran.
2. Im Handy-**Browser** einfügen (Chrome oder Safari, nicht die HA-App).
3. Mit dem eigenen Home-Assistant-Benutzer anmelden.
4. Browser-Menü → **„Zum Startbildschirm hinzufügen“**.

> **Nicht das Dashboard als Verknüpfung speichern**, sondern diese Adresse öffnen und dann „Zum Startbildschirm hinzufügen“. Richtig ist es, wenn die Adresse auf **`/einkaufsliste/app/`** endet. Sonst landest du auf der Home-Assistant-Startseite, und ohne Netz steht da nur „Keine Verbindung“. Steht bei Einstellungen → Offline-App keine Adresse (keine externe https-Adresse bzw. kein Nabu Casa in HA hinterlegt): deine eigene externe Adresse eintippen und `/einkaufsliste/app/` anhängen, z. B. `https://mein-zuhause.de/einkaufsliste/app/`.

**Zurück-Taste:** geht in der App Schritt für Schritt zurück (Fenster zu, Einstellungen eine Stufe hoch, Laden-Modus aus). Erst auf der normalen Liste geht die App zu. Das gilt auch in der **HA-Karte im Dashboard**: Zurück schließt ein Fenster nach dem anderen, bevor die Seite verlassen wird.

**Schnellmenü (Android):** Lange aufs App-Symbol drücken → Eintragen · Laden-Modus · Scannen – die App geht gleich an der richtigen Stelle auf. (Auf dem iPhone gibt es das für Web-Apps nicht.)

**Nur mit Netz:** neue Barcodes nachschlagen, Produkt-Infos, Rezept-Links, neue Fotos, Sicherung.

**Fotos auch ohne Netz:** Solange Netz da ist, holt die Offline-App die Fotos aller **offenen Artikel** schon mal in den Speicher (höchstens 80). Im Funkloch im Laden sind sie dann trotzdem da. Abgehakt oder von der Liste weg = das Foto wird aus dem Offline-Speicher wieder gelöscht.

**Nachschicken bei geschlossener App:** Unter **Android mit Chrome** schickt die App gemerkte Änderungen auch dann nach, wenn sie zu ist – Android weckt sie kurz auf, sobald wieder Netz da ist (wann genau, entscheidet Android; bei strengem Akkusparen kann es dauern). Auf dem **iPhone** geht das nicht, dort wird beim nächsten Öffnen nachgeschickt. Jede App hat ihre eigene Warteschlange: Was in der Offline-App gemerkt ist, schickt auch nur die Offline-App nach.

**Anmelden:** Die App hat ein eigenes kleines Anmeldefenster (Benutzername, Passwort und – falls eingeschaltet – der 2-Faktor-Code). Es benutzt dieselbe offizielle Anmeldung von Home Assistant wie die normale Anmeldeseite: dieselben Benutzer, dieselben Rechte, dieselbe Sperre nach falschen Versuchen. Wer eine besondere Anmeldung nutzt (z. B. „vertrauenswürdige Netzwerke“), tippt unten auf **„Mit der Home-Assistant-Seite anmelden“**.

**Hinter einem Reverse Proxy (Caddy, nginx …):** Die App braucht von außen nur diese drei Bereiche: `/einkaufsliste/*`, `/auth/*` und `/api/*` (genau genommen reicht bei `/api/` die Live-Verbindung `/api/websocket`, plus `/api/einkaufsliste/pdf/*` für die PDF in der HA-App). Ehrlich gesagt: Mit `/auth/` und `/api/websocket` ist die normale Home-Assistant-Anmeldung von außen erreichbar. Wer sich anmeldet, darf alles, was sein Benutzer darf – nicht nur die Einkaufsliste. Am besten einen eigenen Benutzer **ohne Admin-Rechte** mit starkem Passwort nehmen und `ip_ban_enabled` anlassen.

Gut zu wissen: Es braucht eine **https**-Adresse (z. B. Nabu Casa). Ändern zwei Leute gleichzeitig dasselbe, gewinnt die letzte Änderung. iPhones löschen den Offline-Speicher manchmal, wenn die App wochenlang nicht geöffnet wurde – dann einmal mit Netz öffnen.

</details>

Lizenz: MIT · Produktdaten: [Open Food Facts](https://world.openfoodfacts.org) (ODbL) · Symbole in der Offline-App: [Material Design Icons](https://pictogrammers.com) (Apache 2.0) · Barcode-Leser in der Offline-App: [ZXing-js](https://github.com/zxing-js/library) (Apache 2.0)
