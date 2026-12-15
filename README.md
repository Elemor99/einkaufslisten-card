<img src="docs/icon.png" width="96" align="right" alt="Icon">

# Einkaufsliste für Home Assistant

**English?** → [README in English](README.en.md)

**Die Familien-Einkaufsliste direkt im Dashboard.** Mehrere Geschäfte, Kategorien, Rezepte und Live-Sync auf allen Handys. Hinter jedem Artikel steht, wer ihn eingetragen hat. Gekauftes wird abgehakt und bleibt als „schon mal gekauft“ stehen – beim nächsten Mal ist es mit einem Tipp wieder drauf.

> **Offiziell in HACS** (seit 04.11.2026): einfach in HACS nach **Einkaufsliste** suchen, kein eigenes Repository mehr nötig.

---

## Installation

1. **HACS** öffnen (ab Home Assistant 2026.11: **Einstellungen → Marketplace**) und nach **Einkaufsliste** suchen. Oder oben einfach auf „In HACS öffnen“ tippen.
2. **Herunterladen**, danach **Home Assistant neu starten**.
3. **Einstellungen → Geräte & Dienste → Integration hinzufügen → Einkaufsliste** (Aufräum-Tag und Uhrzeit stellst du später in der Karte ein: Einstellungen → Aufräumen.)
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


<details><summary>Eintragen, abhaken, wischen, Laden-Modus, Öffnungszeiten, Filialen und Rezepte – <i>aufklappen</i></summary>

**Eintragen:** Name tippen, grüner Haken ✓. Die Knöpfe darunter: Menge · Eigene Notiz · Für · Foto (am Handy: Kamera · Galerie · Einfügen · Foto suchen – die Kamera öffnet sich über https direkt in der Karte; in der HA-App über die lokale http-Adresse geht gleich die Galerie auf. Am PC: Fenster zum Reinziehen, **Strg + V** (z. B. Screenshot aus dem Prospekt) oder Auswählen) · alle Favoriten auf die Liste (Produkt beim Bearbeiten mit „Favorit“ markieren; was schon draufsteht, kommt nicht doppelt) · alles leeren. Geschäft und Kategorie sind meist schon richtig ausgewählt. Ein Geschäft fehlt? In der Auswahl **„Neues Geschäft …“** – nur den Namen tippen, den Rest später in Einstellungen. Bekannte Ketten (Aldi, Lidl, Rewe, Edeka, dm, Rossmann …) bekommen dabei gleich ihre Logo-Farbe; in Einstellungen → Geschäfte geht das schon beim Tippen, und eine selbst gewählte Farbe bleibt.

## Offline-App

<details><summary>Die ganze Karte als App aufs Handy – öffnet auch ohne Netz – <i>aufklappen</i></summary>

Die **komplette Karte** als eigene App auf dem Startbildschirm – mit Rezepten, Koch-Modus, Gar-Zeiten, Einstellungen und Kamera-Scanner. Sie öffnet auch **ohne Netz** mit dem letzten Stand.

1. Die Adresse kopieren: in **Einstellungen → App & Info → Offline-App** oder in der **Anleitung** (Knopf „Anleitung“ ganz unten) – so kommen auch alle ohne Zahnrad dran.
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
