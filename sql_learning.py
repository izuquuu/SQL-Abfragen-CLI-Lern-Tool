#!/usr/bin/env python3
"""
SQL Prüfungsvorbereitung - Interaktives CLI Lernprogramm
=========================================================
Ein Terminal-basiertes Tool zum Üben von SQL-Abfragen mit automatischer
Aufgabengenerierung und Lösungsüberprüfung.
"""

import sqlite3
import os
import sys
import random
import json
from datetime import datetime
from pathlib import Path
import re

# Optional: readline support for arrow-key history and in-line editing
try:
    import readline
    import rlcompleter
    import atexit

    HISTFILE = os.path.join(os.path.expanduser('~'), '.sql_learning_history')
    try:
        readline.read_history_file(HISTFILE)
    except Exception:
        # no history yet
        pass

    atexit.register(lambda: readline.write_history_file(HISTFILE))
    # enable tab completion
    try:
        readline.parse_and_bind('tab: complete')
    except Exception:
        try:
            readline.parse_and_bind('bind ^I rl_complete')
        except Exception:
            pass
except Exception:
    # readline not available in this environment
    pass

# ANSI Color Codes für schöne Ausgabe
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    END = '\033[0m'

def print_header(text):
    """Druckt einen formatierten Header."""
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'='*70}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.CYAN}{text.center(70)}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.BLUE}{'='*70}{Colors.END}\n")

def print_success(text):
    """Druckt Erfolgsmeldung."""
    print(f"{Colors.GREEN}✓ {text}{Colors.END}")

def print_error(text):
    """Druckt Fehlermeldung."""
    print(f"{Colors.RED}✗ {text}{Colors.END}")

def print_info(text):
    """Druckt Info-Meldung."""
    print(f"{Colors.CYAN}ℹ {text}{Colors.END}")

def print_warning(text):
    """Druckt Warnung."""
    print(f"{Colors.YELLOW}⚠ {text}{Colors.END}")

class SQLLearningTool:
    """Hauptklasse für das SQL-Lernprogramm."""
    
    def __init__(self):
        self.learning_db_path = "sql_learning.db"
        self.custom_db_path = "custom.db"
        self.db_path = self.learning_db_path  # aktuell aktive DB
        self.mode = "learning"  # learning oder custom
        self.stats_path = "stats.json"
        self.conn = None
        self.cursor = None
        self.stats = self.load_stats()
        self.current_task = None
        
        # SQL Keywords aus dem Prüfungskatalog
        self.sql_keywords = {
            'DELETE': {'difficulty': 'easy', 'category': 'DML'},
            'INSERT': {'difficulty': 'easy', 'category': 'DML'},
            'UPDATE': {'difficulty': 'medium', 'category': 'DML'},
            'SELECT': {'difficulty': 'easy', 'category': 'Query'},
            'FROM': {'difficulty': 'easy', 'category': 'Query'},
            'WHERE': {'difficulty': 'easy', 'category': 'Query'},
            'DISTINCT': {'difficulty': 'medium', 'category': 'Query'},
            'JOIN': {'difficulty': 'medium', 'category': 'Join'},
            'INNER JOIN': {'difficulty': 'medium', 'category': 'Join'},
            'LEFT JOIN': {'difficulty': 'medium', 'category': 'Join'},
            'RIGHT JOIN': {'difficulty': 'hard', 'category': 'Join'},
            'COUNT': {'difficulty': 'medium', 'category': 'Aggregate'},
            'SUM': {'difficulty': 'medium', 'category': 'Aggregate'},
            'AVG': {'difficulty': 'medium', 'category': 'Aggregate'},
            'MAX': {'difficulty': 'medium', 'category': 'Aggregate'},
            'MIN': {'difficulty': 'medium', 'category': 'Aggregate'},
            'GROUP BY': {'difficulty': 'medium', 'category': 'Aggregate'},
            'HAVING': {'difficulty': 'hard', 'category': 'Aggregate'},
            'ORDER BY': {'difficulty': 'easy', 'category': 'Sorting'},
            'LIMIT': {'difficulty': 'easy', 'category': 'Other'},
            'Subquery': {'difficulty': 'hard', 'category': 'Advanced'},
            'CASE': {'difficulty': 'hard', 'category': 'Other'},
            'IN': {'difficulty': 'medium', 'category': 'Operators'},
            'BETWEEN': {'difficulty': 'medium', 'category': 'Operators'},
            'LIKE': {'difficulty': 'medium', 'category': 'Operators'},
            'IS NULL': {'difficulty': 'medium', 'category': 'Operators'},
            'EXISTS': {'difficulty': 'hard', 'category': 'Operators'},
        }
        
        # Aufgaben-Templates
        self.task_templates = self.init_task_templates()
    
    def init_task_templates(self):
        """Initialisiert alle Aufgaben-Templates."""
        return [
            # SELECT Grundlagen
            {
                'keywords': ['SELECT', 'FROM'],
                'difficulty': 'easy',
                'description': 'Zeige alle Daten aus der Tabelle Studenten an.',
                'solution': 'SELECT * FROM Studenten;',
                'hint': 'Verwende SELECT * um alle Spalten auszuwählen.'
            },
            {
                'keywords': ['SELECT', 'FROM'],
                'difficulty': 'easy',
                'description': 'Zeige alle Daten aus der Tabelle Professoren an.',
                'solution': 'SELECT * FROM Professoren;',
            },
            
            # WHERE Bedingungen
            {
                'keywords': ['SELECT', 'FROM', 'WHERE'],
                'difficulty': 'easy',
                'description': 'Finde alle Studenten, die im Semester 7 oder höher sind.',
                'solution': 'SELECT * FROM Studenten WHERE semester >= 7;'
            },
            {
                'keywords': ['SELECT', 'FROM', 'WHERE'],
                'difficulty': 'easy',
                'description': 'Zeige alle Produkte mit einem Preis über 500 Euro an.',
                'solution': 'SELECT * FROM Produkte WHERE preis > 500;'
            },
            {
                'keywords': ['SELECT', 'FROM', 'WHERE'],
                'difficulty': 'easy',
                'description': 'Finde alle Mitarbeiter aus der Abteilung mit ID 1.',
                'solution': 'SELECT * FROM Mitarbeiter WHERE abteilung_id = 1;'
            },
            
            # AND/OR
            {
                'keywords': ['SELECT', 'FROM', 'WHERE', 'AND'],
                'difficulty': 'easy',
                'description': 'Finde alle Studenten aus dem Fachbereich Informatik (ID 1), die im Semester 5 oder höher sind.',
                'solution': 'SELECT * FROM Studenten WHERE fachbereich_id = 1 AND semester >= 5;'
            },
            
            # ORDER BY
            {
                'keywords': ['SELECT', 'FROM', 'ORDER BY'],
                'difficulty': 'easy',
                'description': 'Zeige alle Professoren sortiert nach Gehalt (absteigend) an.',
                'solution': 'SELECT * FROM Professoren ORDER BY gehalt DESC;'
            },
            {
                'keywords': ['SELECT', 'FROM', 'ORDER BY'],
                'difficulty': 'easy',
                'description': 'Zeige alle Produkte sortiert nach Name (alphabetisch aufsteigend) an.',
                'solution': 'SELECT * FROM Produkte ORDER BY name ASC;'
            },
            
            # DISTINCT
            {
                'keywords': ['SELECT', 'DISTINCT', 'FROM'],
                'difficulty': 'medium',
                'description': 'Zeige alle eindeutigen Städte aus der Kundentabelle an.',
                'solution': 'SELECT DISTINCT stadt FROM Kunden;'
            },
            
            # COUNT
            {
                'keywords': ['SELECT', 'COUNT', 'FROM'],
                'difficulty': 'medium',
                'description': 'Zähle die Anzahl der Studenten.',
                'solution': 'SELECT COUNT(*) FROM Studenten;'
            },
            {
                'keywords': ['SELECT', 'COUNT', 'FROM'],
                'difficulty': 'medium',
                'description': 'Wie viele Bestellungen gibt es insgesamt?',
                'solution': 'SELECT COUNT(*) FROM Bestellungen;'
            },
            {
                'keywords': ['SELECT', 'COUNT', 'FROM', 'WHERE'],
                'difficulty': 'medium',
                'description': 'Wie viele Studenten sind im Semester 7 oder höher?',
                'solution': 'SELECT COUNT(*) FROM Studenten WHERE semester >= 7;'
            },
            
            # AVG, SUM, MIN, MAX
            {
                'keywords': ['SELECT', 'AVG', 'FROM'],
                'difficulty': 'medium',
                'description': 'Berechne das durchschnittliche Gehalt aller Professoren.',
                'solution': 'SELECT AVG(gehalt) FROM Professoren;'
            },
            {
                'keywords': ['SELECT', 'SUM', 'FROM'],
                'difficulty': 'medium',
                'description': 'Berechne die Gesamtsumme aller Bestellungen (gesamtbetrag).',
                'solution': 'SELECT SUM(gesamtbetrag) FROM Bestellungen;'
            },
            {
                'keywords': ['SELECT', 'MAX', 'MIN', 'FROM'],
                'difficulty': 'medium',
                'description': 'Finde den höchsten und niedrigsten Produktpreis.',
                'solution': 'SELECT MAX(preis) AS max_preis, MIN(preis) AS min_preis FROM Produkte;'
            },
            
            # GROUP BY
            {
                'keywords': ['SELECT', 'COUNT', 'FROM', 'GROUP BY'],
                'difficulty': 'medium',
                'description': 'Zähle wie viele Studenten es pro Fachbereich gibt. Zeige fachbereich_id und Anzahl.',
                'solution': 'SELECT fachbereich_id, COUNT(*) as anzahl FROM Studenten GROUP BY fachbereich_id;'
            },
            {
                'keywords': ['SELECT', 'AVG', 'FROM', 'GROUP BY'],
                'difficulty': 'medium',
                'description': 'Berechne den durchschnittlichen Preis pro Kategorie. Zeige kategorie_id und Durchschnittspreis.',
                'solution': 'SELECT kategorie_id, AVG(preis) as durchschnitt FROM Produkte GROUP BY kategorie_id;'
            },
            {
                'keywords': ['SELECT', 'SUM', 'FROM', 'GROUP BY'],
                'difficulty': 'medium',
                'description': 'Berechne die Gesamtsumme der Bestellungen pro Kunde. Zeige kunde_id und Gesamtsumme.',
                'solution': 'SELECT kunde_id, SUM(gesamtbetrag) as summe FROM Bestellungen GROUP BY kunde_id;'
            },
            
            # HAVING
            {
                'keywords': ['SELECT', 'COUNT', 'FROM', 'GROUP BY', 'HAVING'],
                'difficulty': 'hard',
                'description': 'Finde alle Fachbereiche mit mehr als 3 Studenten. Zeige fachbereich_id und Anzahl.',
                'solution': 'SELECT fachbereich_id, COUNT(*) as anzahl FROM Studenten GROUP BY fachbereich_id HAVING COUNT(*) > 3;'
            },
            {
                'keywords': ['SELECT', 'AVG', 'FROM', 'GROUP BY', 'HAVING'],
                'difficulty': 'hard',
                'description': 'Finde alle Kategorien mit einem durchschnittlichen Produktpreis über 200 Euro.',
                'solution': 'SELECT kategorie_id, AVG(preis) as durchschnitt FROM Produkte GROUP BY kategorie_id HAVING AVG(preis) > 200;'
            },
            
            # INNER JOIN
            {
                'keywords': ['SELECT', 'FROM', 'INNER JOIN'],
                'difficulty': 'medium',
                'description': 'Zeige alle Studenten mit ihrem Fachbereichsnamen. Verwende einen INNER JOIN.',
                'solution': 'SELECT s.vorname, s.nachname, f.name FROM Studenten s INNER JOIN Fachbereiche f ON s.fachbereich_id = f.fachbereich_id;'
            },
            {
                'keywords': ['SELECT', 'FROM', 'INNER JOIN'],
                'difficulty': 'medium',
                'description': 'Zeige alle Vorlesungen mit dem Namen des Professors. Verwende einen JOIN.',
                'solution': 'SELECT v.titel, p.vorname, p.nachname FROM Vorlesungen v INNER JOIN Professoren p ON v.professor_id = p.professor_id;'
            },
            {
                'keywords': ['SELECT', 'FROM', 'INNER JOIN'],
                'difficulty': 'medium',
                'description': 'Zeige alle Produkte mit ihrem Kategorienamen.',
                'solution': 'SELECT p.name, k.name as kategorie FROM Produkte p INNER JOIN Kategorien k ON p.kategorie_id = k.kategorie_id;'
            },
            
            # LEFT JOIN
            {
                'keywords': ['SELECT', 'FROM', 'LEFT JOIN'],
                'difficulty': 'medium',
                'description': 'Zeige alle Kunden und ihre Bestellungen (falls vorhanden). Verwende LEFT JOIN.',
                'solution': 'SELECT k.vorname, k.nachname, b.bestellung_id FROM Kunden k LEFT JOIN Bestellungen b ON k.kunde_id = b.kunde_id;'
            },
            
            # Mehrfache JOINs
            {
                'keywords': ['SELECT', 'FROM', 'INNER JOIN'],
                'difficulty': 'hard',
                'description': 'Zeige alle Bestellpositionen mit Produktnamen und Kundennamen. Verbinde Bestellpositionen, Bestellungen, Produkte und Kunden.',
                'solution': '''SELECT k.vorname, k.nachname, p.name, bp.menge 
FROM Bestellpositionen bp 
INNER JOIN Bestellungen b ON bp.bestellung_id = b.bestellung_id 
INNER JOIN Kunden k ON b.kunde_id = k.kunde_id 
INNER JOIN Produkte p ON bp.produkt_id = p.produkt_id;'''
            },
            
            # LIKE
            {
                'keywords': ['SELECT', 'FROM', 'WHERE', 'LIKE'],
                'difficulty': 'medium',
                'description': "Finde alle Studenten deren Nachname mit 'M' beginnt.",
                'solution': "SELECT * FROM Studenten WHERE nachname LIKE 'M%';"
            },
            {
                'keywords': ['SELECT', 'FROM', 'WHERE', 'LIKE'],
                'difficulty': 'medium',
                'description': "Finde alle Produkte deren Name das Wort 'Laptop' enthält.",
                'solution': "SELECT * FROM Produkte WHERE name LIKE '%Laptop%';"
            },
            
            # IN
            {
                'keywords': ['SELECT', 'FROM', 'WHERE', 'IN'],
                'difficulty': 'medium',
                'description': 'Zeige alle Studenten aus den Fachbereichen 1, 2 und 3.',
                'solution': 'SELECT * FROM Studenten WHERE fachbereich_id IN (1, 2, 3);'
            },
            
            # BETWEEN
            {
                'keywords': ['SELECT', 'FROM', 'WHERE', 'BETWEEN'],
                'difficulty': 'medium',
                'description': 'Finde alle Produkte mit einem Preis zwischen 100 und 500 Euro.',
                'solution': 'SELECT * FROM Produkte WHERE preis BETWEEN 100 AND 500;'
            },
            
            # IS NULL
            {
                'keywords': ['SELECT', 'FROM', 'WHERE', 'IS NULL'],
                'difficulty': 'medium',
                'description': 'Finde alle Bestellungen die noch nicht versendet wurden (versanddatum ist NULL).',
                'solution': 'SELECT * FROM Bestellungen WHERE versanddatum IS NULL;'
            },
            
            # Subquery
            {
                'keywords': ['SELECT', 'FROM', 'WHERE', 'Subquery'],
                'difficulty': 'hard',
                'description': 'Finde alle Produkte die teurer sind als der Durchschnittspreis. Verwende eine Subquery.',
                'solution': 'SELECT * FROM Produkte WHERE preis > (SELECT AVG(preis) FROM Produkte);'
            },
            {
                'keywords': ['SELECT', 'FROM', 'WHERE', 'IN', 'Subquery'],
                'difficulty': 'hard',
                'description': 'Finde alle Studenten die mindestens eine Prüfung geschrieben haben. Verwende IN und eine Subquery.',
                'solution': 'SELECT * FROM Studenten WHERE student_id IN (SELECT DISTINCT student_id FROM Pruefungsleistungen);'
            },
            
            # LIMIT
            {
                'keywords': ['SELECT', 'FROM', 'ORDER BY', 'LIMIT'],
                'difficulty': 'easy',
                'description': 'Zeige die 5 teuersten Produkte. Sortiere nach Preis absteigend und limitiere auf 5 Ergebnisse.',
                'solution': 'SELECT * FROM Produkte ORDER BY preis DESC LIMIT 5;'
            },
            
            # CASE
            {
                'keywords': ['SELECT', 'FROM', 'CASE'],
                'difficulty': 'hard',
                'description': 'Zeige alle Studenten mit einer Kategorie: "Anfänger" (Semester 1-2), "Fortgeschritten" (3-6), "Abschluss" (7+). Verwende CASE.',
                'solution': '''SELECT vorname, nachname, semester,
CASE 
    WHEN semester <= 2 THEN 'Anfänger'
    WHEN semester <= 6 THEN 'Fortgeschritten'
    ELSE 'Abschluss'
END as kategorie
FROM Studenten;'''
            },
            
            # UPDATE
            {
                'keywords': ['UPDATE', 'WHERE'],
                'difficulty': 'medium',
                'description': 'Erhöhe das Semester aller Studenten mit student_id <= 5 um 1. (Wird nicht wirklich ausgeführt)',
                'solution': 'UPDATE Studenten SET semester = semester + 1 WHERE student_id <= 5;',
                'hint': 'UPDATE ohne WHERE ändert ALLE Zeilen!',
                'simulate': True
            },
            
            # DELETE
            {
                'keywords': ['DELETE', 'FROM', 'WHERE'],
                'difficulty': 'easy',
                'description': 'Lösche alle Produktbewertungen mit einer Bewertung von 1 oder 2. (Wird simuliert)',
                'solution': 'DELETE FROM Produktbewertungen WHERE bewertung <= 2;',
                'simulate': True
            },
            
            # INSERT
            {
                'keywords': ['INSERT', 'VALUES'],
                'difficulty': 'easy',
                'description': 'Füge einen neuen Fachbereich ein: ID 6, Name "Biologie", Gebäude "Gebäude F", Budget 2000000.00, Gründungsjahr 1985. (Wird simuliert)',
                'solution': "INSERT INTO Fachbereiche VALUES (6, 'Biologie', 'Gebäude F', 2000000.00, 1985);",
                'simulate': True
            },
            
            # Komplexe Abfragen
            {
                'keywords': ['SELECT', 'FROM', 'INNER JOIN', 'GROUP BY', 'ORDER BY'],
                'difficulty': 'hard',
                'description': 'Zeige pro Fachbereich die Anzahl der Professoren und das durchschnittliche Gehalt. Sortiere nach Anzahl absteigend.',
                'solution': '''SELECT f.name, COUNT(p.professor_id) as anzahl, AVG(p.gehalt) as durchschnittsgehalt
FROM Fachbereiche f
LEFT JOIN Professoren p ON f.fachbereich_id = p.fachbereich_id
GROUP BY f.fachbereich_id, f.name
ORDER BY anzahl DESC;'''
            },
            {
                'keywords': ['SELECT', 'FROM', 'INNER JOIN', 'WHERE', 'GROUP BY', 'HAVING'],
                'difficulty': 'hard',
                'description': 'Finde alle Produkte die mehr als 2 Bewertungen haben und einen Durchschnitt von mindestens 4 Sternen erreichen.',
                'solution': '''SELECT p.name, COUNT(pb.bewertung_id) as anzahl_bewertungen, AVG(pb.bewertung) as durchschnitt
FROM Produkte p
INNER JOIN Produktbewertungen pb ON p.produkt_id = pb.produkt_id
GROUP BY p.produkt_id, p.name
HAVING COUNT(pb.bewertung_id) > 2 AND AVG(pb.bewertung) >= 4;'''
            },
        ]
    
    def init_database(self):
        """Initialisiert die Datenbank mit dem Schema."""
        print_info("Initialisiere Learning-Datenbank...")
        
        # Lade Schema-Datei
        schema_file = Path("database_schema.sql")
        if not schema_file.exists():
            print_error("database_schema.sql nicht gefunden!")
            print_info("Bitte stelle sicher, dass die Datei im gleichen Verzeichnis liegt.")
            sys.exit(1)
        
        with open(schema_file, 'r', encoding='utf-8') as f:
            schema = f.read()
        
        # Learning DB
        conn = sqlite3.connect(self.learning_db_path)
        cursor = conn.cursor()
        cursor.executescript(schema)
        conn.commit()
        conn.close()
        
        # Custom DB (leer initialisieren)
        if not Path(self.custom_db_path).exists():
            conn = sqlite3.connect(self.custom_db_path)
            conn.close()
            print_info("Custom-Datenbank erstellt.")
        
        # Verbinde mit aktueller DB
        self.connect_to_current_db()
        print_success("Datenbanken erfolgreich initialisiert!")
    
    def connect_to_current_db(self):
        """Verbindet mit der aktuell ausgewählten Datenbank."""
        if self.conn:
            self.conn.close()
        self.conn = sqlite3.connect(self.db_path)
        self.cursor = self.conn.cursor()
    
    def load_stats(self):
        """Lädt Statistiken aus JSON-Datei."""
        if Path(self.stats_path).exists():
            with open(self.stats_path, 'r') as f:
                stats = json.load(f)
                stats['keywords_covered'] = set(stats.get('keywords_covered', []))
                return stats
        return {
            'tasks_solved': 0,
            'tasks_attempted': 0,
            'current_streak': 0,
            'keywords_covered': set(),
            'task_history': []
        }
    
    def save_stats(self):
        """Speichert Statistiken in JSON-Datei."""
        stats_copy = self.stats.copy()
        stats_copy['keywords_covered'] = list(stats_copy['keywords_covered'])
        with open(self.stats_path, 'w') as f:
            json.dump(stats_copy, f, indent=2)
    
    def generate_task(self, difficulty=None, keyword=None):
        """Generiert eine neue Aufgabe."""
        filtered = self.task_templates
        
        if difficulty:
            filtered = [t for t in filtered if t['difficulty'] == difficulty]
        
        if keyword:
            filtered = [t for t in filtered if keyword in t['keywords']]
        
        if not filtered:
            print_warning("Keine Aufgaben für diese Filter gefunden!")
            filtered = self.task_templates
        
        self.current_task = random.choice(filtered)
        return self.current_task
    
    def display_task(self, task):
        """Zeigt die aktuelle Aufgabe an."""
        difficulty_colors = {
            'easy': Colors.GREEN,
            'medium': Colors.YELLOW,
            'hard': Colors.RED
        }
        difficulty_labels = {
            'easy': 'Einfach',
            'medium': 'Mittel',
            'hard': 'Schwer'
        }
        
        color = difficulty_colors[task['difficulty']]
        label = difficulty_labels[task['difficulty']]
        
        print(f"\n{Colors.BOLD}Aufgabe:{Colors.END} {task['description']}")
        print(f"{Colors.BOLD}Schwierigkeit:{Colors.END} {color}{label}{Colors.END}")
        
        if 'hint' in task:
            print(f"{Colors.CYAN}💡 Hinweis: {task['hint']}{Colors.END}")
        
        if task.get('simulate'):
            print(f"{Colors.YELLOW}⚠ Diese Abfrage wird nur simuliert (nicht wirklich ausgeführt){Colors.END}")
    
    def normalize_sql(self, sql):
        """Normalisiert SQL für Vergleich."""
        # Entferne Kommentare
        sql = re.sub(r'--.*$', '', sql, flags=re.MULTILINE)
        # Entferne mehrfache Leerzeichen
        sql = re.sub(r'\s+', ' ', sql)
        # Entferne Leerzeichen um Klammern
        sql = re.sub(r'\s*\(\s*', '(', sql)
        sql = re.sub(r'\s*\)\s*', ')', sql)
        # Entferne Leerzeichen um Kommas
        sql = re.sub(r'\s*,\s*', ',', sql)
        # Uppercase
        sql = sql.upper().strip()
        # Entferne trailing Semikolon
        sql = sql.rstrip(';')
        return sql
    
    def execute_query(self, query):
        """Führt eine SQL-Abfrage aus."""
        try:
            self.cursor.execute(query)
            
            # Für SELECT: hole Ergebnisse
            if query.strip().upper().startswith('SELECT'):
                results = self.cursor.fetchall()
                columns = [desc[0] for desc in self.cursor.description] if self.cursor.description else []
                return {'success': True, 'results': results, 'columns': columns}
            else:
                # Für INSERT/UPDATE/DELETE: hole Anzahl betroffener Zeilen
                affected = self.cursor.rowcount
                # Rollback für simulate-Aufgaben
                self.conn.rollback()
                return {'success': True, 'affected': affected}
                
        except sqlite3.Error as e:
            return {'success': False, 'error': str(e)}
    
    def format_table(self, columns, rows):
        """Formatiert Ergebnisse als Tabelle."""
        if not rows:
            return "Keine Ergebnisse gefunden."
        
        # Berechne Spaltenbreiten
        col_widths = [len(str(col)) for col in columns]
        for row in rows:
            for i, val in enumerate(row):
                col_widths[i] = max(col_widths[i], len(str(val)))
        
        # Erstelle Trennlinie
        separator = '+' + '+'.join('-' * (w + 2) for w in col_widths) + '+'
        
        # Header
        header = '|' + '|'.join(f" {str(col):<{col_widths[i]}} " for i, col in enumerate(columns)) + '|'
        
        # Rows
        table_rows = []
        for row in rows:
            table_row = '|' + '|'.join(f" {str(val):<{col_widths[i]}} " for i, val in enumerate(row)) + '|'
            table_rows.append(table_row)
        
        # Zusammensetzen
        table = [separator, header, separator] + table_rows + [separator]
        return '\n'.join(table)
    
    def check_solution(self, user_query):
        """Prüft die Lösung des Benutzers."""
        if not self.current_task:
            print_error("Keine aktuelle Aufgabe!")
            return
        
        # Führe User-Query aus
        print_info("Führe deine Abfrage aus...")
        user_result = self.execute_query(user_query)
        
        if not user_result['success']:
            print_error(f"SQL-Fehler: {user_result['error']}")
            return
        
        # Führe Lösung aus
        solution_result = self.execute_query(self.current_task['solution'])

        # Vergleiche
        if 'results' in user_result and 'results' in solution_result:
            # SELECT-Abfrage: vergleiche nur Daten, nicht Spaltennamen
            from collections import Counter

            # Prüfe: gleiche Anzahl Spalten
            user_cols = user_result.get('columns', [])
            sol_cols = solution_result.get('columns', [])

            if len(user_cols) != len(sol_cols):
                correct = False
            else:
                # Vergleiche nur die Datenwerte (ignoriere Spaltennamen)
                def row_key(row):
                    out = []
                    for v in row:
                        if v is None:
                            out.append(None)
                        elif isinstance(v, (int, float)):
                            out.append(float(v))
                        else:
                            out.append(str(v))
                    return tuple(out)

                try:
                    user_serial = [row_key(r) for r in user_result['results']]
                    sol_serial = [row_key(r) for r in solution_result['results']]
                    correct = Counter(user_serial) == Counter(sol_serial)
                except Exception:
                    correct = (user_result['results'] == solution_result['results'])

            print("\n" + "="*70)
            if correct:
                print_success("RICHTIG! Deine Lösung ist korrekt!")
                self.stats['tasks_solved'] += 1
                self.stats['current_streak'] += 1
                for kw in self.current_task['keywords']:
                    self.stats['keywords_covered'].add(kw)
                # Aufgabe abgeschlossen
                self.current_task = None
                print_info("Aufgabe abgeschlossen. Tippe 'new' für eine neue Aufgabe.")
            else:
                print_error("FALSCH! Das Ergebnis stimmt nicht überein.")
                self.stats['current_streak'] = 0

            self.stats['tasks_attempted'] += 1

            # Zeige Ergebnis
            print(f"\n{Colors.BOLD}Dein Ergebnis:{Colors.END}")
            if user_result['results']:
                print(self.format_table(user_result['columns'], user_result['results']))
            else:
                print("Keine Ergebnisse")

            if not correct:
                print(f"\n{Colors.BOLD}Erwartetes Ergebnis:{Colors.END}")
                if solution_result['results']:
                    print(self.format_table(solution_result['columns'], solution_result['results']))
                else:
                    print("Keine Ergebnisse")

        else:
            # INSERT/UPDATE/DELETE
            print_success(f"Abfrage erfolgreich! {user_result.get('affected', 0)} Zeilen betroffen.")
            print_info("Bei Datenänderungen wird nicht automatisch geprüft. Vergleiche mit der Musterlösung.")
            self.stats['tasks_attempted'] += 1
        
        # Speichere in History
        self.stats['task_history'].append({
            'task': self.current_task['description'],
            'user_query': user_query,
            'correct': correct if 'results' in user_result else None,
            'timestamp': datetime.now().isoformat()
        })
        
        self.save_stats()
        print("="*70)
    
    def show_solution(self):
        """Zeigt die Musterlösung an."""
        if not self.current_task:
            print_error("Keine aktuelle Aufgabe!")
            return
        
        print(f"\n{Colors.BOLD}{Colors.YELLOW}{'='*70}{Colors.END}")
        print(f"{Colors.BOLD}{Colors.YELLOW}💡 MUSTERLÖSUNG{Colors.END}")
        print(f"{Colors.BOLD}{Colors.YELLOW}{'='*70}{Colors.END}\n")
        print(self.current_task['solution'])
        
        # Führe aus und zeige Ergebnis
        result = self.execute_query(self.current_task['solution'])
        if result['success'] and 'results' in result:
            print(f"\n{Colors.BOLD}Ergebnis:{Colors.END}")
            if result['results']:
                print(self.format_table(result['columns'], result['results']))
            else:
                print("Keine Ergebnisse")
        
        print(f"\n{Colors.BOLD}{Colors.YELLOW}{'='*70}{Colors.END}\n")
    
    def show_stats(self):
        """Zeigt Statistiken an."""
        print_header("📊 STATISTIKEN")
        
        success_rate = 0
        if self.stats['tasks_attempted'] > 0:
            success_rate = (self.stats['tasks_solved'] / self.stats['tasks_attempted']) * 100
        
        print(f"{Colors.BOLD}Aufgaben versucht:{Colors.END} {self.stats['tasks_attempted']}")
        print(f"{Colors.BOLD}Aufgaben gelöst:{Colors.END} {self.stats['tasks_solved']}")
        print(f"{Colors.BOLD}Erfolgsrate:{Colors.END} {success_rate:.1f}%")
        print(f"{Colors.BOLD}Aktuelle Serie:{Colors.END} {self.stats['current_streak']}")
        print(f"{Colors.BOLD}Keywords gelernt:{Colors.END} {len(self.stats['keywords_covered'])}/{len(self.sql_keywords)}")
        
        if self.stats['keywords_covered']:
            print(f"\n{Colors.BOLD}Gelernte Keywords:{Colors.END}")
            for kw in sorted(self.stats['keywords_covered']):
                print(f"  • {kw}")
        
        if self.stats['task_history']:
            print(f"\n{Colors.BOLD}Letzte 5 Aufgaben:{Colors.END}")
            for entry in self.stats['task_history'][-5:]:
                status = "✓" if entry.get('correct') else "✗" if entry.get('correct') is False else "○"
                color = Colors.GREEN if entry.get('correct') else Colors.RED if entry.get('correct') is False else Colors.YELLOW
                print(f"  {color}{status}{Colors.END} {entry['task'][:60]}...")
    
    def show_schema(self):
        """Zeigt Datenbankschema an."""
        print_header("📋 DATENBANKSCHEMA")
        
        # Hole alle Tabellen
        self.cursor.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name;")
        tables = self.cursor.fetchall()
        
        for (table_name,) in tables:
            print(f"\n{Colors.BOLD}{Colors.CYAN}{table_name}{Colors.END}")
            
            # Hole Spalten
            self.cursor.execute(f"PRAGMA table_info({table_name});")
            columns = self.cursor.fetchall()
            
            for col in columns:
                col_name = col[1]
                col_type = col[2]
                pk = " (PRIMARY KEY)" if col[5] else ""
                print(f"  • {col_name}: {col_type}{pk}")
    
    def reset_stats(self):
        """Setzt Statistiken zurück."""
        confirm = input(f"\n{Colors.YELLOW}Möchtest du wirklich alle Statistiken zurücksetzen? (ja/nein): {Colors.END}")
        if confirm.lower() == 'ja':
            self.stats = {
                'tasks_solved': 0,
                'tasks_attempted': 0,
                'current_streak': 0,
                'keywords_covered': set(),
                'task_history': []
            }
            self.save_stats()
            print_success("Statistiken wurden zurückgesetzt!")
        else:
            print_info("Abgebrochen.")
    
    def interactive_mode(self):
        """Startet den interaktiven Modus."""
        print_header("🎓 SQL PRÜFUNGSVORBEREITUNG - INTERAKTIVES LERNPROGRAMM")
        print(f"{Colors.CYAN}Willkommen! Tippe 'help' für eine Liste aller Befehle.{Colors.END}\n")
        
        def prompt_prefix():
            """Gibt einen kurzen Task-Indicator zurück, der links im Prompt angezeigt wird."""
            if not self.current_task:
                return ''
            desc = self.current_task.get('description', '')
            # kurz halten
            maxlen = 28
            short = desc if len(desc) <= maxlen else desc[:maxlen-3] + '...'
            return f"{Colors.BOLD}{Colors.YELLOW}[{short}]{Colors.END} "

        while True:
            try:
                prefix = prompt_prefix()
                mode_indicator = f"{Colors.BOLD}{Colors.YELLOW}[{self.mode.upper()}]{Colors.END} "
                cmd = input(f"{prefix}{mode_indicator}{Colors.BOLD}{Colors.BLUE}sql-learning>{Colors.END} ").strip()
                
                if not cmd:
                    continue
                
                if cmd == 'exit' or cmd == 'quit':
                    print_info("Auf Wiedersehen!")
                    break
                
                elif cmd == 'help':
                    self.show_help()
                
                elif cmd == 'new' or cmd == 'task':
                    task = self.generate_task()
                    self.display_task(task)
                
                elif cmd.startswith('new '):
                    parts = cmd.split()
                    difficulty = parts[1] if len(parts) > 1 else None
                    if difficulty in ['easy', 'medium', 'hard']:
                        task = self.generate_task(difficulty=difficulty)
                        self.display_task(task)
                    else:
                        print_error("Ungültige Schwierigkeit! Verwende: easy, medium, hard")
                
                elif cmd == 'solution' or cmd == 'show':
                    self.show_solution()
                
                elif cmd == 'stats':
                    self.show_stats()
                
                elif cmd == 'schema':
                    self.show_schema()
                
                elif cmd == 'reset':
                    self.reset_stats()
                
                elif cmd == 'mode':
                    print_info(f"Aktueller Modus: {self.mode}")
                    print_info("Verfügbare Modi: learning, custom")
                    print_info("Wechsle mit: mode learning / mode custom")
                
                elif cmd.startswith('mode '):
                    new_mode = cmd.split()[1]
                    if new_mode in ['learning', 'custom']:
                        self.mode = new_mode
                        self.db_path = self.learning_db_path if new_mode == 'learning' else self.custom_db_path
                        self.connect_to_current_db()
                        print_success(f"Modus gewechselt zu: {self.mode}")
                        if self.mode == 'custom':
                            print_info("Im Custom-Modus kannst du CREATE TABLE, DROP TABLE, etc. verwenden.")
                            self.current_task = None  # Tasks nur im Learning-Modus
                    else:
                        print_error("Ungültiger Modus! Verwende: learning oder custom")
                
                elif cmd == 'check':
                    print_info("Gib deine SQL-Abfrage ein (mehrere Zeilen möglich, beende mit ';' in neuer Zeile):")
                    query_lines = []
                    while True:
                        line = input("  ")
                        query_lines.append(line)
                        if line.strip() == ';':
                            break
                    query = '\n'.join(query_lines[:-1]) + query_lines[-1]
                    self.check_solution(query)
                
                elif cmd.startswith('sql '):
                    # Direkter SQL-Befehl
                    query = cmd[4:]
                    
                    # Im Learning-Modus: blockiere DDL
                    if self.mode == 'learning':
                        query_upper = query.strip().upper()
                        ddl_keywords = ['CREATE', 'DROP', 'ALTER', 'TRUNCATE']
                        if any(query_upper.startswith(kw) for kw in ddl_keywords):
                            print_error("DDL-Befehle (CREATE, DROP, etc.) sind nur im Custom-Modus erlaubt!")
                            print_info("Wechsle mit: mode custom")
                            continue
                    
                    result = self.execute_query(query)
                    if result['success']:
                        if 'results' in result:
                            print(self.format_table(result['columns'], result['results']))
                        else:
                            print_success(f"Erfolgreich ausgeführt! {result.get('affected', 0)} Zeilen betroffen.")
                    else:
                        print_error(f"Fehler: {result['error']}")
                    # Wenn eine Aufgabe aktiv ist (nur Learning-Modus), prüfe die Lösung automatisch
                    if self.current_task and self.mode == 'learning':
                        # Verwende dieselbe Query für die Prüfung
                        try:
                            self.check_solution(query)
                        except Exception as e:
                            print_error(f"Fehler beim Prüfen: {e}")
                
                else:
                    print_error(f"Unbekannter Befehl: {cmd}. Tippe 'help' für Hilfe.")
            
            except KeyboardInterrupt:
                print("\n")
                print_info("Verwende 'exit' zum Beenden.")
            except Exception as e:
                print_error(f"Fehler: {e}")
    
    def show_help(self):
        """Zeigt Hilfe an."""
        print_header("📖 HILFE")
        
        commands = [
            ("help", "Zeigt diese Hilfe an"),
            ("new [difficulty]", "Generiert neue Aufgabe (optional: easy, medium, hard)"),
            ("task", "Generiert neue Aufgabe"),
            ("check", "Prüft deine Lösung (gibt dann SQL-Query ein)"),
            ("solution", "Zeigt Musterlösung an"),
            ("show", "Zeigt Musterlösung an"),
            ("stats", "Zeigt Statistiken an"),
            ("schema", "Zeigt Datenbankschema an"),
            ("reset", "Setzt Statistiken zurück"),
            ("mode", "Zeigt aktuellen Modus an"),
            ("mode <learning|custom>", "Wechselt zwischen Learning- und Custom-Datenbank"),
            ("sql <query>", "Führt SQL-Abfrage direkt aus"),
            ("exit", "Beendet das Programm"),
            ("quit", "Beendet das Programm"),
        ]
        
        for cmd, desc in commands:
            print(f"{Colors.BOLD}{Colors.CYAN}{cmd:<20}{Colors.END} {desc}")
    
    def run(self):
        """Haupteinstiegspunkt."""
        # Initialisiere Datenbank
        self.init_database()
        
        # Starte interaktiven Modus
        self.interactive_mode()
        
        # Cleanup
        if self.conn:
            self.conn.close()


def main():
    """Hauptfunktion."""
    tool = SQLLearningTool()
    tool.run()


if __name__ == "__main__":
    main()
