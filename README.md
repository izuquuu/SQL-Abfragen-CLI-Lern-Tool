# 🎓 SQL Prüfungsvorbereitung - CLI Lernprogramm

Ein **interaktives Terminal-Tool** zur Vorbereitung auf SQL-Prüfungen mit automatischer Aufgabengenerierung und integrierter Lösungsüberprüfung.

## 📋 Inhalt

- `sql_learning.py` - Das Hauptprogramm (interaktives CLI-Tool)
- `database_schema.sql` - Umfangreiche Beispieldatenbank mit Testdaten
- `README.md` - Diese Anleitung

## 🚀 Installation & Start

### Voraussetzungen

- Python 3.7 oder höher
- SQLite3 (meist schon in Python enthalten)

### Installation

1. **Dateien herunterladen:**
   - `sql_learning.py`
   - `database_schema.sql`

2. **Beide Dateien in das gleiche Verzeichnis legen**

3. **Ausführbar machen (Linux/Mac):**
   ```bash
   chmod +x sql_learning.py
   ```

### Starten

```bash
# Linux/Mac
python3 sql_learning.py

# Windows
python sql_learning.py
```

## 🎮 Verwendung

### Interaktiver Modus

Nach dem Start befindest du dich im interaktiven Modus:

```
=================================================================
           🎓 SQL PRÜFUNGSVORBEREITUNG - INTERAKTIVES LERNPROGRAMM           
=================================================================

Willkommen! Tippe 'help' für eine Liste aller Befehle.

sql-learning>
```

### Befehle

| Befehl | Beschreibung |
|--------|-------------|
| `help` | Zeigt alle verfügbaren Befehle |
| `new` oder `task` | Generiert eine neue zufällige Aufgabe |
| `new easy` | Generiert eine einfache Aufgabe |
| `new medium` | Generiert eine mittelschwere Aufgabe |
| `new hard` | Generiert eine schwere Aufgabe |
| `check` | Prüft deine SQL-Lösung |
| `solution` oder `show` | Zeigt die Musterlösung an |
| `stats` | Zeigt deine Statistiken |
| `schema` | Zeigt das Datenbankschema |
| `reset` | Setzt Statistiken zurück |
| `sql <query>` | Führt SQL-Abfrage direkt aus |
| `exit` oder `quit` | Beendet das Programm |

## 📝 Beispiel-Workflow

### 1. Neue Aufgabe generieren

```
sql-learning> new

Aufgabe: Finde alle Studenten, die im Semester 7 oder höher sind.
Schwierigkeit: Einfach
Keywords: SELECT, FROM, WHERE
```

### 2. Lösung eingeben und prüfen

```
sql-learning> check
ℹ Gib deine SQL-Abfrage ein (mehrere Zeilen möglich, beende mit ';' in neuer Zeile):
  SELECT * FROM Studenten WHERE semester >= 7;
  ;

ℹ Führe deine Abfrage aus...

======================================================================
✓ RICHTIG! Deine Lösung ist korrekt!

Dein Ergebnis:
+------------+----------------+--------+-----------+...
| student_id | matrikelnummer | vorname| nachname  |...
+------------+----------------+--------+-----------+...
| 1          | MAT2021001     | Max    | Mustermann|...
| 2          | MAT2021002     | Lisa   | Meier     |...
+------------+----------------+--------+-----------+...
======================================================================
```

### 3. Musterlösung ansehen

```
sql-learning> solution

======================================================================
💡 MUSTERLÖSUNG
======================================================================

SELECT * FROM Studenten WHERE semester >= 7;

Ergebnis:
+------------+----------------+--------+-----------+...
| student_id | matrikelnummer | vorname| nachname  |...
+------------+----------------+--------+-----------+...
```

### 4. Statistiken ansehen

```
sql-learning> stats

======================================================================
                           📊 STATISTIKEN                            
======================================================================

Aufgaben versucht: 15
Aufgaben gelöst: 12
Erfolgsrate: 80.0%
Aktuelle Serie: 3
Keywords gelernt: 18/26

Gelernte Keywords:
  • AND
  • AVG
  • COUNT
  • FROM
  • GROUP BY
  • INNER JOIN
  • SELECT
  • WHERE
```

## 📊 Datenbankstruktur

Die Datenbank umfasst **drei komplexe Systeme** mit **18 Tabellen**:

### 🎓 Universitätssystem
- Fachbereiche, Professoren, Studenten
- Vorlesungen, Vorlesungsteilnahmen
- Prüfungen, Prüfungsleistungen

### 🏢 HR-/Unternehmenssystem
- Abteilungen, Mitarbeiter (hierarchisch)
- Gehaltszahlungen, Projekte
- Projektzuweisungen

### 🛒 E-Commerce-System
- Kunden, Kategorien (hierarchisch), Produkte
- Lagerbestand, Produktbewertungen
- Bestellungen, Bestellpositionen

### Schema ansehen

```
sql-learning> schema

======================================================================
                         📋 DATENBANKSCHEMA                          
======================================================================

Studenten
  • student_id: INTEGER (PRIMARY KEY)
  • matrikelnummer: VARCHAR(20)
  • vorname: VARCHAR(50)
  • nachname: VARCHAR(50)
  • geburtsdatum: DATE
  • fachbereich_id: INTEGER
  • einschreibungsdatum: DATE
  • email: VARCHAR(100)
  • semester: INTEGER
```

## 🎯 Abgedeckte SQL-Konzepte

### ✅ Datenabfrage
- SELECT, FROM, WHERE, DISTINCT
- ORDER BY, LIMIT
- Mehrere Tabellen kombinieren

### ✅ Logische Operatoren
- AND, OR, NOT
- IN, BETWEEN, LIKE
- IS NULL

### ✅ Joins
- INNER JOIN
- LEFT JOIN / LEFT OUTER JOIN
- Mehrfache JOINs

### ✅ Aggregatfunktionen
- COUNT(), SUM(), AVG(), MIN(), MAX()
- GROUP BY
- HAVING

### ✅ Erweiterte Konzepte
- Subqueries (Unterabfragen)
- EXISTS
- CASE WHEN

### ✅ Datenmanipulation
- INSERT INTO ... VALUES
- UPDATE ... SET ... WHERE
- DELETE FROM ... WHERE

## 📈 Schwierigkeitsgrade

### 🟢 Einfach (Easy)
- Grundlegende SELECT-Abfragen
- WHERE-Bedingungen
- ORDER BY, LIMIT
- Einfache Aggregatfunktionen

**Beispiel:**
```sql
SELECT * FROM Studenten WHERE semester >= 7;
```

### 🟡 Mittel (Medium)
- JOINs (INNER, LEFT)
- GROUP BY
- Mehrere Bedingungen
- LIKE, IN, BETWEEN

**Beispiel:**
```sql
SELECT s.vorname, s.nachname, f.name 
FROM Studenten s 
INNER JOIN Fachbereiche f 
ON s.fachbereich_id = f.fachbereich_id;
```

### 🔴 Schwer (Hard)
- HAVING
- Subqueries
- CASE WHEN
- Komplexe Multi-Table-JOINs
- EXISTS

**Beispiel:**
```sql
SELECT * FROM Produkte 
WHERE preis > (SELECT AVG(preis) FROM Produkte);
```

## 💡 Tipps zur Nutzung

### Für Anfänger

1. **Starte mit einfachen Aufgaben:**
   ```
   sql-learning> new easy
   ```

2. **Nutze die Musterlösung:**
   - Keine Scheu, sie anzusehen und zu verstehen
   - Versuche dann eine ähnliche Aufgabe ohne Lösung

3. **Übe regelmäßig:**
   - Jeden Tag 5-10 Aufgaben
   - Konsistenz ist wichtiger als Menge

### Für Fortgeschrittene

1. **Mische Schwierigkeitsgrade:**
   ```
   sql-learning> new medium
   sql-learning> new hard
   ```

2. **Setze dir Ziele:**
   - 10 Aufgaben in Folge richtig
   - 90% Erfolgsrate erreichen
   - Alle Keywords abdecken

3. **Experimentiere:**
   - Teste verschiedene Lösungswege
   - Verwende `sql <query>` für freies Experimentieren

### SQL-Abfragen direkt ausführen

Du kannst auch direkt SQL-Abfragen ausführen:

```
sql-learning> sql SELECT COUNT(*) FROM Studenten;

+----------+
| COUNT(*) |
+----------+
| 25       |
+----------+
```

## 🔧 Erweiterte Funktionen

### Statistiken-Tracking

Alle deine Aktivitäten werden gespeichert:

- ✅ Anzahl gelöster Aufgaben
- 📊 Erfolgsrate
- 🔥 Aktuelle Serie (aufeinanderfolgende richtige Lösungen)
- 🏆 Abgedeckte Keywords
- 📝 Aufgabenverlauf (letzte 5 Aufgaben)

Statistiken werden in `stats.json` gespeichert und bleiben erhalten.

### Datenbank wird bei jedem Start neu initialisiert

Die Übungsdatenbank wird bei jedem Start aus `database_schema.sql` neu geladen. So kannst du:
- Gefahrlos DELETE/UPDATE üben
- Immer mit sauberen Daten starten
- Kein Risiko, Daten zu "verlieren"

## 🎓 Empfohlener Lernplan

### Woche 1-2: Grundlagen
```bash
# Täglich 10 einfache Aufgaben
sql-learning> new easy
```
**Ziel:** SELECT, WHERE, ORDER BY, grundlegende Operatoren

### Woche 3-4: Fortgeschritten
```bash
# Täglich 10 mittelschwere Aufgaben
sql-learning> new medium
```
**Ziel:** JOINs, Aggregatfunktionen, GROUP BY

### Woche 5-6: Expertenthemen
```bash
# Täglich 10 schwere Aufgaben
sql-learning> new hard
```
**Ziel:** Subqueries, HAVING, komplexe JOINs

### Woche 7: Prüfungssimulation
```bash
# Gemischt, Zeitlimit setzen
sql-learning> new
```
**Ziel:** 80%+ Erfolgsrate bei gemischten Aufgaben

## 🐛 Fehlerbehandlung

### Häufige Fehler und Lösungen

**"no such table"**
```
✗ SQL-Fehler: no such table: studenten
```
→ Tabelle falsch geschrieben! SQLite ist case-sensitive: `Studenten` nicht `studenten`

**"ambiguous column name"**
```
✗ SQL-Fehler: ambiguous column name: name
```
→ Bei JOINs Aliase verwenden: `s.name` statt nur `name`

**"syntax error near..."**
```
✗ SQL-Fehler: syntax error near "FORM"
```
→ Tippfehler: `FROM` nicht `FORM`

### Tipps bei Fehlern

1. **Prüfe die Syntax sorgfältig**
   - Kommas an der richtigen Stelle?
   - Klammern geschlossen?
   - Schlüsselwörter richtig geschrieben?

2. **Schaue dir die Musterlösung an**
   ```
   sql-learning> solution
   ```

3. **Teste schrittweise**
   ```
   sql-learning> sql SELECT * FROM Studenten LIMIT 3;
   ```

## 📁 Dateistruktur

Nach dem ersten Start werden folgende Dateien erstellt:

```
your-folder/
├── sql_learning.py        # Das Hauptprogramm
├── database_schema.sql    # Datenbankschema (muss vorhanden sein!)
├── sql_learning.db        # SQLite-Datenbank (wird erstellt)
└── stats.json            # Statistiken (wird erstellt)
```

**Wichtig:** `database_schema.sql` muss im gleichen Verzeichnis wie `sql_learning.py` liegen!

## ❓ Häufige Fragen

**Q: Kann ich eigene Aufgaben hinzufügen?**
A: Ja! Öffne `sql_learning.py` und ergänze `self.task_templates` in der `init_task_templates()` Methode.

**Q: Werden meine Datenänderungen gespeichert?**
A: Nein, die Datenbank wird bei jedem Start neu initialisiert. Das ist Absicht, damit du gefahrlos üben kannst!

**Q: Bleiben meine Statistiken erhalten?**
A: Ja! Statistiken werden in `stats.json` gespeichert und bleiben zwischen Sessions erhalten.

**Q: Kann ich das Tool offline nutzen?**
A: Ja! Alles läuft lokal, keine Internetverbindung nötig.

**Q: Funktioniert das auf Windows?**
A: Ja! Python und SQLite funktionieren auf Windows, Linux und Mac.

**Q: Die Farben werden nicht angezeigt?**
A: Verwende ein modernes Terminal (Windows Terminal, iTerm2, GNOME Terminal). CMD auf Windows zeigt keine Farben.

## 🎨 Features

✨ **50+ Aufgaben** verschiedener Schwierigkeitsgrade
🎯 **Automatische Lösungsprüfung** mit detailliertem Feedback
📊 **Statistik-Tracking** mit Persistenz
🎨 **Farbige Ausgabe** für bessere Lesbarkeit
📋 **Tabellarische Ergebnisse** übersichtlich formatiert
🔄 **Reproduzierbare Umgebung** durch Datenbank-Reset
💡 **Musterlösungen** auf Knopfdruck
🏆 **Gamification** durch Streaks und Erfolgsrate

## 📝 Lizenz & Hinweise

- ✅ Frei nutzbar für persönliches Lernen
- ✅ Anpassbar und erweiterbar
- ⚠️ Keine Garantie für Vollständigkeit
- ℹ️ Basiert auf SQLite-Syntax

## 🚀 Viel Erfolg!

Nutze das Tool regelmäßig und systematisch. SQL lernt man am besten durch praktisches Üben!

**Tipp:** Setze dir kleine, erreichbare Ziele:
- Tag 1: 5 einfache Aufgaben
- Tag 2: 5 einfache + 2 mittelschwere
- Tag 3: 3 einfache + 5 mittelschwere
- ...

---

**Erstellt:** Februar 2025  
**Version:** 1.0 (CLI Edition)  
**Sprache:** Python 3  
**Datenbank:** SQLite3
