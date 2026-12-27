# 🥗 Mealie-Grocy Bridge Integration für Home Assistant

Diese maßgeschneiderte Home Assistant Integration schließt die Lücke zwischen deiner Rezeptverwaltung (**Mealie**) und deiner Vorratsdatenbank (**Grocy**). Sie analysiert vollautomatisch im Hintergrund, welche Zutaten deiner Rezepte bereits im Haus sind, berechnet einen intelligenten Match-Score und erlaubt es dir, Mahlzeiten direkt zu planen oder fehlende Zutaten mit einem Klick auf deine Einkaufsliste zu setzen.

---

## 🚀 Features & Kernfunktionen

- **Automatischer API-Abgleich:** Vergleicht im Hintergrund Mealie-Rezeptzutaten direkt mit dem aktuellen Grocy-Warenbestand.
- **Intelligenter Match-Score mit MHD-Logik:** Berechnet prozentual, wie gut ein Rezept zu deinen vorhandenen Vorräten passt. Zutaten, die in Kürze ablaufen (innerhalb der nächsten 30 Tage) oder bereits abgelaufen sind, verleihen dem Rezept automatisch einen **Score-Bonus von +15 %**, um Lebensmittelverschwendung aktiv zu verhindern.
- **MHD-Status pro Zutat (NEU):**
  - 🟥 **expired** → Zutat ist bereits abgelaufen
  - 🟧 **expiring** → Zutat läuft in den nächsten 30 Tagen ab
  - 🟩 **normal** → keine Auffälligkeit
- **Visuelle Frontend-Markierung:**
  - Abgelaufene Zutaten werden **rot und fett** dargestellt
  - Bald ablaufende Zutaten werden **orange und fett** dargestellt
  - Normale Zutaten bleiben standardmäßig formatiert
- **MHD-Warnindikator:** Rezepte mit kritischen Mindesthaltbarkeitsdaten erhalten ein Kennzeichen (`hasExpiring`), um im Frontend optisch markiert werden zu können.
- **8-Tage-Speiseplan-Filter:** Rezepte, die bereits für die nächsten 8 Tage im Mealie-Speiseplan eingetragen sind, werden automatisch aus den Vorschlägen ausgeblendet.
- **Dynamische Ausschlussliste mit Basics-Isolierung:** Standardzutaten und Gewürze (z. B. Salz, Pfeffer, Wasser, Öl) werden über die Integrations-Optionen ignoriert. Diese werden nun vollautomatisch bereinigt und separat zur hübschen Frontend-Anzeige bereitgestellt.

---

## ✨ Neu 

- **Ab Version 0.5.11**
  - Einkaufslisten-Sync rechnet Grocy-Mengen über die Produkt-Umrechnungen in die Einkaufseinheit um (aufgerundet auf ganze Stück); ohne Umrechnung wird die Lagereinheit angezeigt
- **Ab Version 0.5.8**
  - Kalorien-Reichweite nennt die Artikel ohne Kalorien in Grocy beim Namen (bis zu 8)
- **Ab Version 0.5.7**
  - Notvorratskarte zeigt die **Kalorien-Reichweite**: Menge × kcal je Lagereinheit (Grocy-Feld „Kalorien“, z. B. per Open-Food-Facts-Abgleich gefüllt) gegen 2.200 kcal je Erwachsener und Tag, Kinder mit 70 %. Zählt nur Artikel, die in einer Gruppe der Karte zählen; Artikel ohne Kalorien werden gemeldet, Platzhalter (1 kcal) zählen nicht. Anpassbar über `kcal_per_adult`
  - Der Vorrat-Sensor liefert dafür `calories` je Artikel
- **Ab Version 0.5.6**
  - Kalorien-Platzhalter werden je Einheit erkannt: bei g/ml nur Werte unter 0,1 kcal, sonst bis 1 kcal – echte Werte wie 0,7 kcal/g (Apfelmus) oder 1 kcal/g bleiben unangetastet und werden nicht erneut gemeldet
  - Meldet Open Food Facts 0 kcal, wird nichts geschrieben (der Hinweis steht unter `skipped`)
  - `coverage` zählt Platzhalter mit der Einheit des Produkts
- **Ab Version 0.5.5**
  - Open-Food-Facts-Abgleich ersetzt von Grocy vorbelegte Kalorien-Platzhalter (1 kcal); Bericht zeigt alt und neu
  - `limit` zählt nur noch echte Abfragen bei Open Food Facts, damit nicht erledigbare Produkte das Limit nicht aufbrauchen

- **Ab Version 0.5.4**
  - **Wöchentlicher Open-Food-Facts-Abgleich:** in den Optionen aktivierbar (Wochentag und Uhrzeit), schreibt bis zu 50 Produkte pro Lauf und meldet per `notify.notify`, was ergänzt wurde oder geprüft werden muss
  - Haushaltsartikel (Spülmittel, Seife, Tabs, Weichspüler …) werden auch ohne Reinigungs-Produktgruppe am Namen erkannt und übersprungen
  - Bericht enthält `coverage`: Produkte gesamt, mit Barcode, mit Kalorien, mit Bild (Stand vor dem Lauf)

- **Ab Version 0.5.3**
  - Open-Food-Facts-Abgleich übergeht Haushaltsartikel: Produktgruppen mit Reinigung, Haushalt, Drogerie, Hygiene, Kosmetik oder Tierbedarf im Namen werden nicht abgefragt (zusätzlich per `exclude_product_groups`)
  - Namensprüfung: weicht der Open-Food-Facts-Name stark vom Grocy-Namen ab (falscher Barcode?), wird nichts geschrieben, sondern unter `name_mismatch` gemeldet; mit `confirm_barcodes` trotzdem übernehmen
  - Bericht zeigt die Packungsgröße (`package`), auf der die Kalorien pro Stück beruhen

- **Ab Version 0.5.2**
  - **Neuer Service `mealie_grocy_bridge.enrich_from_openfoodfacts`:** ergänzt fehlende Kalorien und Produktbilder in Grocy über den Barcode aus Open Food Facts – mit Probelauf, nur leere Felder werden gefüllt
  - (0.5.1 enthielt diesen Service versehentlich noch nicht)

- **Ab Version 0.5.0**
  - **Notvorratskarte rechnet realistisch:** Artikel in „Stück“ zählen jetzt über typische Packungsgrößen statt mit 0 g
  - Zusammengesetzte Namen werden erkannt („Glasnudeln“, „Bio-Wienerle“, „Dosenmais“); Würzmittel, Saucen, Snacks und Haushaltsartikel zählen nicht mehr mit
  - Jeder Artikel zählt in genau einer Gruppe; Instant-Nudeln zählen wieder als Getreide
  - Grocy-Produktgruppen haben Vorrang vor den Suchbegriffen, eigene Zuordnung über `product_groups`
  - Gesamtanzeige „Notvorrat reicht für“ richtet sich nach der schwächsten Gruppe statt nach dem Durchschnitt
  - Neue Option `water_liters` für Wasser, das nicht in Grocy erfasst ist
  - Hinweis auf abgelaufene Artikel; `sensor.mealie_grocy_vorrat` liefert zusätzlich `best_before_date`
  - Tests für die Kartenlogik: `node --test tests/*.mjs`

- **Ab Version 0.4.0**
  - **Grocy-Einkaufsliste → To-do-Liste:** Die Bridge überträgt die Grocy-Einkaufsliste auf die konfigurierte To-do-Liste (z. B. Bring) und ersetzt damit den bisherigen n8n-Flow. Aktivierung in den Optionen, siehe Abschnitt unten
  - Neuer Service `mealie_grocy_bridge.sync_shopping_list` (sofortige Übernahme, liefert optional eine Zusammenfassung zurück)
  - Neues Event `mealie_grocy_bridge_shopping_list_synced` nach jedem Lauf, z. B. für Telegram-Benachrichtigungen
  - Sensoren heißen wieder kurz („Mealie Grocy Bridge Kochvorschläge“ statt doppeltem Namen); Entity-IDs bleiben unverändert

- **Ab Version 0.3.0**
  - Rezeptdetails werden zwischengespeichert und nur bei Änderungen in Mealie neu geladen – deutlich weniger API-Last und schnellerer Start
  - Grocy-Bestandseinträge kommen in einer einzigen Abfrage statt einer pro Lagerort
  - Die Karte wird automatisch als Lovelace-Ressource unter `/mealie_grocy_bridge_ui/mealie-grocy-card.js` registriert (vorher defekt). Eine manuell angelegte Ressource mit anderem Pfad bitte entfernen
  - Services akzeptieren `recipe_id` (empfohlen); `recipe_index` bleibt als Fallback. Die Karte nutzt die ID, damit nach einem Refresh nicht versehentlich ein anderes Rezept gebucht wird
  - `add_missing_ingredients` überspringt Zutaten, die schon offen auf der Liste stehen
  - Fällt der Mealie-Speiseplan kurz aus, bleibt der letzte Stand erhalten, statt geplante Rezepte wieder vorzuschlagen
  - Basiszutaten treffen nur noch ganze Wörter oder Wortenden („Olivenöl“ → Öl, aber „Honigmelone“ ist kein Honig)
  - Einrichtung prüft die Verbindung zu Mealie und Grocy; Tokens als Passwortfelder; Optionen sind übersetzt
  - Matching-Logik in eigenes Modul `matching.py` ausgelagert, mit Unit-Tests
  - Mindestversion Home Assistant 2024.11

- **Ab Version 0.2.9**
  - Bestandssuche direkt in der Lagerortkarte, ohne zusätzliche API-Abfragen
  - Durchsucht Artikelname, Lagerort, Produktgruppe, Einheit, Menge, MHD und Status
  - Zeigt bei aktiver Suche Trefferzahl und Gesamtzahl an
  - Robusteres Laden bei versehentlich mehrfach registrierter Frontend-Ressource
- **Ab Version 0.2.8**
  - Aufteilung der bisher gebündelten Daten auf drei Sensoren für Rezepte/Essensplanung, Bestand und Notvorrat
  - Der Kochvorschlags-Sensor enthält keinen Grocy-Gesamtbestand mehr und erzeugt dadurch deutlich kleinere Attribute
  - Der Bestands-Sensor löst die tatsächlichen aktuellen Grocy-Lagerorte je Produkt auf; bei älteren Grocy-Versionen wird auf den Produkt-Standardlagerort zurückgefallen
  - Neue Bestandskarte gruppiert Artikel nach Lagerort und zeigt Menge, Einheit und MHD-Status
  - Die Notvorratskarte verwendet standardmäßig den kompakten Vorrats-Sensor
- **Ab Version 0.2.6-beta.11**
  - Gesamtansicht der Notvorratskarte zeigt jetzt den mittleren Abdeckungswert aller Kategorien als Gesamt-Prozent
  - Gesamtansicht zeigt zusaetzlich die durchschnittliche Reichweite in Tagen statt nur den schlechtesten Einzelwert
  - Engpass bleibt weiterhin sichtbar ueber die knappste Kategorie mit Prozent und Tagen
- **Ab Version 0.2.6-beta.10**
  - Notvorratskarte zaehlt bei Grundnahrungsmitteln jetzt konservativer und naeher an der offiziellen PDF-Vorlage
  - Instant-/Snackprodukte wie Ramen, YumYum oder Chapaghetti zaehlen nicht mehr als verlaessliche Notfall-Grundversorgung
  - Oele werden robuster erkannt und Fonds/Bruehen nicht mehr als Protein fehlklassifiziert
- **Ab Version 0.2.6-beta.9**
  - Notvorratskarte zeigt jetzt die geladene Karten-/Integrationsversion direkt im Footer
  - "Vollstaendig abgedeckt" zeigt Prozent und Tage der knappsten Kategorie
  - Kategorien mit 0% Abdeckung werden explizit hervorgehoben
- **Ab Version 0.2.6-beta.8**
  - Notvorratskarte nutzt fuer Mengen und Einheiten jetzt vorrangig echte Grocy-Stock-Felder
  - `stock_items` enthaelt zusaetzlich `amount_source` und `unit_source` zur Diagnose
  - Abgelaufene Artikel werden in der Krisenvorsorge nicht mehr mitgerechnet
  - Fehlzuordnungen bei kurzen Keywords und Instantnudeln wurden reduziert
- **Strukturierte Zutaten-Objekte im Sensor:**
  - Zutaten werden nicht mehr als einfache Strings geliefert
  - Jede Zutat enthält nun:
    - `name`
    - `status` (`expired | expiring | normal`)
- **Klare visuelle Trennung im Dashboard:**
  - Verhindert Verwechslung zwischen „Einkaufen“, „läuft bald ab“ und „abgelaufen“
- **Feingranulare Farbsteuerung im Frontend:**
  - Statusbasierte Darstellung direkt im Lovelace UI möglich
- **Verbesserte Datenbasis für Automationen:**
  - Status kann nun auch für zukünftige Automationen genutzt werden (z. B. Benachrichtigungen oder Einkaufsempfehlungen)

Ab Version 0.2.5
<img width="511" height="757" alt="image" src="https://github.com/user-attachments/assets/f9dfaae3-9d62-4950-95e1-efe39bf625e4" />
 
- **Aktueller Speiseplan in der Karte (NEU):**
  - Optional direkt unterhalb der Rezeptvorschläge sichtbar
  - Zeigt die laufende Samstag-bis-Samstag-Woche aus Mealie
- **Blätterbare Rezeptseiten (NEU):**
  - Wenn mehr Rezepte vorhanden sind als angezeigt werden sollen, kann durch die restlichen VorschlÃ¤ge geblÃ¤ttert werden
  - Funktioniert auch in responsiven, schmalen Dashboard-Layouts
vier verschiedene Darstellungsmöglichkeiten

---

## 🛠️ Registrierte Dienste (Services)

Die Integration stellt nach der Installation zwei native Dienste zur Verfügung.

---

### 1. `mealie_grocy_bridge.set_to_next_free_day`

Nimmt das angegebene Rezept, sucht vollautomatisch den nächsten freien Tag für den gewählten Mahlzeit-Typ im Mealie-Speiseplan der kommenden 30 Tage und bucht es dort ein.

*Zusätzlich wird eine native Home Assistant Push-Benachrichtigung mit dem Namen des Gerichts und dem gewählten Datum versendet.*

**Parameter:**
- `recipe_id` *(Text, empfohlen)* oder `recipe_index` *(Zahl)* – eines von beiden ist Pflicht
- `selected_date` *(optional, Datum)*
- `entry_type` *(optional: breakfast, lunch, dinner, side; Standard dinner)*

---

### 2. `mealie_grocy_bridge.add_missing_ingredients`

Liest das Attribut `missingIngredients` des ausgewählten Rezepts aus und fügt jede fehlende Zutat einzeln als To-Do-Punkt zu deiner Einkaufsliste hinzu. Bereits offene Einträge werden übersprungen.

**Parameter:**
- `recipe_id` *(Text, empfohlen)* oder `recipe_index` *(Zahl)* – eines von beiden ist Pflicht

---

### 3. `mealie_grocy_bridge.sync_shopping_list`

Überträgt sofort alle offenen Einträge der Grocy-Einkaufsliste auf die konfigurierte To-do-Liste. Mit „Antwort zurückgeben“ (bzw. `response_variable` in Skripten) kommt eine Zusammenfassung zurück: `transferred`, `already_on_list`, `errors`, `status`.

---

### 4. `mealie_grocy_bridge.enrich_from_openfoodfacts`

Ergänzt fehlende Kalorien und Produktbilder in Grocy aus [Open Food Facts](https://world.openfoodfacts.org). Details im Abschnitt unten.

---

## 🥫 Kalorien und Bilder aus Open Food Facts

Der Service sucht alle aktiven Grocy-Produkte mit EAN/UPC-Barcode, denen Kalorien oder ein Bild fehlen, und schlägt sie bei Open Food Facts nach. **Gepflegte Werte werden nie überschrieben**, es werden nur leere Felder gefüllt.

```yaml
# 1. Probelauf: nichts wird geschrieben, die Antwort zeigt, was sich ändern würde
action: mealie_grocy_bridge.enrich_from_openfoodfacts
data:
  dry_run: true
  limit: 15
response_variable: bericht
```

```yaml
# 2. Echter Lauf
action: mealie_grocy_bridge.enrich_from_openfoodfacts
data:
  dry_run: false
  limit: 50
```

| Feld | Standard | Bedeutung |
|------|----------|-----------|
| `dry_run` | `true` | Nur nachschlagen und berichten |
| `limit` | `15` | Höchstens so viele Abfragen bei Open Food Facts pro Lauf (Treffer aus dem Zwischenspeicher zählen nicht mit) |
| `replace_placeholder_calories` | `true` | Von Grocy vorbelegten Platzhalter (je Stück/Liter/kg bis 1 kcal, je g/ml unter 0,1 kcal) durch den Wert aus Open Food Facts ersetzen |
| `include_calories` | `true` | Kalorien ergänzen |
| `include_images` | `true` | Produktbilder hochladen |
| `exclude_product_groups` | leer | Weitere Produktgruppen überspringen (Teil des Namens genügt). Reinigung, Haushalt, Drogerie, Hygiene, Kosmetik und Tierbedarf sind immer ausgeschlossen |
| `name_check` | `true` | Abweichende Namen nicht schreiben, sondern melden |
| `confirm_barcodes` | leer | Barcodes aus `name_mismatch`, die trotzdem geschrieben werden sollen |

**Kalorien-Platzhalter:** Hat Grocy ein Produkt mit 1 kcal vorbelegt (bei Produkten in g/ml: 1 kcal je Packung, also unter 0,1 kcal je Gramm), gilt das als „nicht gepflegt“ und wird ersetzt – im Bericht steht dann `calories_old` neben dem neuen Wert. Echte Werte werden nie überschrieben. Mit `replace_placeholder_calories: false` abschaltbar. `coverage.placeholder_calories` zählt diese Produkte.

**Kalorien:** Grocy speichert Energie pro Lagereinheit, Open Food Facts pro 100 g/ml. Bei Gramm, Kilogramm, Milliliter und Liter wird umgerechnet, bei Stück, Packung, Dose, Glas & Co. über die Packungsgröße aus Open Food Facts. Ohne Packungsgröße bleibt das Feld leer und der Bericht nennt den Grund.

**Bilder:** werden als `off_<barcode>.jpg` in Grocy hochgeladen und dem Produkt zugeordnet.

**Tempo:** Open Food Facts erlaubt 15 Produktabfragen pro Minute. Die Bridge fragt höchstens alle 4,5 Sekunden ab, 15 Abfragen dauern also gut eine Minute. Ergebnisse werden zwischengespeichert (Treffer 7 Tage, kein Treffer 30 Tage) – ein echter Lauf direkt nach dem Probelauf ist deshalb schnell.

**Wöchentlich automatisch:** In den Integrations-Optionen „Kalorien/Bilder wöchentlich aus Open Food Facts ergänzen“ aktivieren und Wochentag und Uhrzeit wählen (Standard Sonntag 03:30). Der Lauf schreibt bis zu 50 Produkte, fragt die Namensprüfung mit ein und schickt nur dann eine Nachricht über `notify.notify`, wenn etwas ergänzt wurde oder ein neuer Name geprüft werden muss. Erst den Service als Probelauf testen.

**Haushaltsartikel:** Neben den Produktgruppen werden typische Namen übersprungen (Reiniger, Spülmittel, Seife, Weichspüler, Tabs, WC, Backpapier, Batterien u. a.).

**Namensprüfung:** Mindestens die Hälfte der Wörter des Grocy-Namens muss im Open-Food-Facts-Namen vorkommen (auch als Wortteil, „Gansterrine“ enthält „Terrine“). Sonst landet das Produkt unter `name_mismatch`. Das ist oft nur ein Sprachunterschied („Thunfisch“ / „Thon“) – dann den Barcode in `confirm_barcodes` eintragen. Ein echter Treffer ist dagegen ein falscher Barcode in Grocy.

**Packungsgröße:** Bei Einheiten wie Stück oder Packung beruhen die Kalorien auf der Packungsgröße (`package` im Bericht). Ist ein Stück in Grocy nur ein Teil der Packung (z. B. eine einzelne Stange aus einem 8er-Pack), passt der Wert nicht – diese Produkte bitte nicht übernehmen.

**Bericht** (Antwort und Event `mealie_grocy_bridge_openfoodfacts_enriched`): `updates` (geplante bzw. geschriebene Änderungen), `name_mismatch`, `excluded_groups`, `coverage`, `not_found` (Barcode bei Open Food Facts unbekannt), `skipped` (gefunden, aber nichts Verwertbares, mit Grund), `without_barcode`, `remaining` (noch offene Produkte über dem Limit), `errors`.

Daten und Bilder von Open Food Facts stehen unter der Open Database License bzw. CC BY-SA – Quelle: Open Food Facts contributors.

---

## 🛒 Grocy-Einkaufsliste übernehmen

In den Optionen der Integration:

| Option | Bedeutung |
|---|---|
| Grocy-Einkaufsliste übernehmen | Schaltet die automatische Übernahme ein |
| Intervall (Minuten) | Wie oft Grocy abgefragt wird (Standard 15, 1–1440) |
| Nach Übernahme in Grocy | „Aus Grocy löschen“ (Standard) oder „In Grocy als erledigt markieren“ |

Verhalten:
- Der Name kommt vom Grocy-Produkt, bei freien Einträgen ohne Produkt von der Notiz.
- Die Beschreibung enthält Menge und Einheit, z. B. „2 Packung für Grocy“.
- Steht ein Artikel schon offen auf der To-do-Liste, wird er nicht doppelt angelegt, aber trotzdem in Grocy entfernt bzw. als erledigt markiert. So taucht er nach dem Abhaken nicht wieder auf.
- Schlägt das Hinzufügen fehl, bleibt der Eintrag in Grocy und wird beim nächsten Lauf erneut versucht.
- Der erste Lauf startet direkt nach dem Hochfahren von Home Assistant.

Beispiel-Automation für eine Benachrichtigung:

```yaml
trigger:
  - trigger: event
    event_type: mealie_grocy_bridge_shopping_list_synced
condition:
  - condition: template
    value_template: "{{ trigger.event.data.transferred | length > 0 or trigger.event.data.errors | length > 0 }}"
action:
  - action: notify.notify
    data:
      title: "Einkaufsliste"
      message: >
        {{ trigger.event.data.transferred | length }} Artikel aus Grocy übernommen
        {%- if trigger.event.data.errors %}, Fehler: {{ trigger.event.data.errors | join(', ') }}{% endif %}
```

---

## 🏗️ Systemarchitektur Backend

Die Integration basiert auf einer zentralen, schlanken Systemarchitektur.

### Sensoren

Alle drei Sensoren verwenden denselben `DataUpdateCoordinator` und aktualisieren standardmäßig alle **30 Minuten**. Es werden also keine drei vollständigen Datenabrufe ausgeführt.

#### `sensor.mealie_grocy_kochvorschlage`

Enthält ausschließlich Rezepte und Essensplanung:

- `recipes` → Rezeptvorschläge mit Matching-, Zutaten- und MHD-Informationen
- `mealplan` → Einträge des konfigurierten Mealie-Speiseplan-Zeitraums
- `mealplan_range` → Beginn, Ende, Modus und Bezeichnung des Zeitraums

Die bisher zusätzlich enthaltenen Attribute `stock_items`, `current_week_mealplan` und `current_week_range` wurden entfernt. `mealplan` und `mealplan_range` ersetzen die beiden doppelten `current_week_*`-Attribute.

#### `sensor.mealie_grocy_bestand`

Enthält den vollständigen Grocy-Bestand für Bestandsansichten:

- `items` → Artikel mit Menge, Einheit, MHD-Status, `location`, `location_id` und `location_source`
- `locations` → kompakte Zähler je Lagerort
- `location_count`, `product_count`, `expiring_count`, `expired_count` → direkte Zusammenfassungen

`location_source` hat den Wert `current_stock`, wenn der tatsächliche aktuelle Lagerort aus Grocy aufgelöst wurde. `product_default` ist der kontrollierte Fallback für ältere oder nicht erreichbare Grocy-Endpunkte. Nicht zugeordnete Artikel werden explizit unter `Nicht zugeordnet` einsortiert.

#### `sensor.mealie_grocy_vorrat`

Enthält eine bewusst kompakte Auswahl der Bestandsfelder, welche die Krisenvorsorge-Karte benötigt:

- `stock_items` → Name, Menge, Einheit, Status, MHD (`best_before_date`), Produktgruppe und Lagerort
- `total_count`, `expiring_count`, `expired_count` → kompakte Zähler

Der Zustand jedes Sensors ist jeweils eine Anzahl: Rezeptvorschläge, Bestandspositionen beziehungsweise für den Notvorrat nutzbare Produkte.

---

## 🎨 Dashboard-Integration (Lovelace Card)

Die Integration bringt eine maßgeschneiderte Lovelace-Karte (`MealieGrocyCard`) direkt mit.

### Visuelles Verhalten der Zutaten

| Status | Darstellung |
|--------|------------|
| `expired` | 🔴 Rot + Fett |
| `expiring` | 🟠 Orange + Fett |
| `normal` | Standardfarbe |

---

### 1. Karte als Ressource registrieren

Die Integration registriert die Karte automatisch als Lovelace-Ressource
(`/mealie_grocy_bridge_ui/mealie-grocy-card.js?v=<Version>`), sofern die
Ressourcen im UI verwaltet werden. Nur wenn deine Ressourcen per YAML verwaltet
werden, trage diese URL selbst als `JavaScript-Modul` ein.

---

### 2. Karten-Features

- Visueller Editor (ha-form)
- Automatische Spaltenanpassung
- Responsive Grid-System
- Keine Scrollbereiche innerhalb der Karten
- Dynamische Höhenanpassung pro Rezept

---

### 3. Konfiguration

| Parameter | Typ | Standard | Beschreibung |
|----------|-----|----------|--------------|
| `type` | String | Pflicht | `custom:mealie-grocy-card` |
| `entity` | String | `sensor.mealie_grocy_kochvorschlage` | Sensor-Entität |
| `recipe_count` | Integer | 4 | Anzahl der Rezepte |
| `recipes_per_row` | Integer | optional | Fixe Spaltenanzahl (leer lassen für Auto-Layout) |

---

### 4. Krisenvorsorge / Notvorrat

Die bestehende Frontend-Ressource enthaelt jetzt zusaetzlich eine zweite, getrennte Karte fuer die Vorratsbewertung:

```yaml
type: custom:mealie-grocy-emergency-card
entity: sensor.mealie_grocy_vorrat
adults: 2
children: 1
days: 10
water_liters: 20          # optional: Wasser, das nicht in Grocy erfasst ist
kcal_per_adult: 2200      # optional: Kalorienbedarf je Erwachsener und Tag (Kinder 70 %)
collapsible: true
initially_collapsed: false
product_groups:           # optional: Grocy-Produktgruppe → Gruppe der Karte
  Konserven Obst: fruit
  Gewürze: none
```

Gültige Ziele für `product_groups`: `grain`, `vegetables`, `fruit`, `milk`, `protein`, `fats`, `drinks` oder `none` (zählt nicht). Ohne Eintrag erkennt die Karte gängige Gruppennamen wie „Nudeln“, „Mehl“ oder „Reinigungsmittel“ selbst; danach greifen feste Regeln und Suchbegriffe im Produktnamen. Jeder Artikel zählt in genau einer Gruppe. Artikel in Stück werden mit typischen Packungsgrößen geschätzt.

Die Gesamtanzeige „Notvorrat reicht für“ nennt die Tage der schwächsten Gruppe – der Vorrat reicht nur so lange wie das, was zuerst ausgeht. Der Durchschnitt aller Gruppen steht als Zusatzinfo darunter.

**Kalorien-Reichweite:** Die Karte rechnet zusätzlich aus, wie viele Tage die Kalorien im Vorrat reichen. Dazu müssen die Kalorien in Grocy gepflegt sein (je Lagereinheit: bei „g“ kcal pro Gramm, bei „Stück“ kcal pro Packung); der Open-Food-Facts-Abgleich füllt sie. Es zählen nur Artikel, die in einer der Gruppen der Karte zählen – Gewürze, Süßes und Snacks nicht. Artikel ohne Kalorienwert stehen als Hinweis darunter und gehen mit 0 in die Summe ein, die Reichweite ist dann eher zu niedrig als zu hoch.

Die Rezeptkarte bleibt unveraendert. Die neue Karte nutzt den bereits vorhandenen Grocy-Datenabruf und zeigt pro Erzeugnisgruppe:

- Deckung in Prozent
- aktuelle Reichweite in Tagen
- erkannte passende Grocy-Produkte

Die Zielwerte orientieren sich an den BLE-Richtwerten fuer den Notvorrat.
Mit `collapsible: true` kann die Karte direkt im Dashboard ein- und ausgeblendet werden.
Mit `initially_collapsed: true` startet sie standardmaessig eingeklappt.

### 5. Bestand nach Lagerorten

Die neue Bestandskarte verwendet den eigenen Bestands-Sensor und gruppiert automatisch nach dem aktuellen Grocy-Lagerort:

```yaml
type: custom:mealie-grocy-inventory-card
entity: sensor.mealie_grocy_bestand
show_empty_location: true
```

Mit `show_empty_location: false` lassen sich Artikel ohne auflösbaren Lagerort ausblenden. Dieselbe Gruppierung kann für eigene Karten oder Automationen direkt aus `items[*].location` erzeugt werden; das kompakte Attribut `locations` eignet sich für Übersichten und Zähler.

Das Suchfeld ist immer sichtbar und filtert die bereits geladenen Bestandsdaten sofort. Neben Artikelnamen können unter anderem Lagerorte sowie die Begriffe `abgelaufen`, `läuft bald ab` und `normal` gesucht werden.

---

### Automatischer Sektions-Modus (Empfohlen)

Die Karte passt sich dynamisch dem Home Assistant Layout an:

```yaml
type: custom:mealie-grocy-card
entity: sensor.mealie_grocy_kochvorschlage
recipe_count: 4
grid_options:
  columns: 24
  rows: auto
recipes_per_row: 4
