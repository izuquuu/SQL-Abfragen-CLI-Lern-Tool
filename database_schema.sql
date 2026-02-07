-- =====================================================
-- UMFASSENDE SQL-ÜBUNGSDATENBANK
-- E-Commerce, Universität & HR System
-- =====================================================

-- Tabellen löschen falls vorhanden
DROP TABLE IF EXISTS Bestellpositionen;
DROP TABLE IF EXISTS Bestellungen;
DROP TABLE IF EXISTS Produktbewertungen;
DROP TABLE IF EXISTS Lagerbestand;
DROP TABLE IF EXISTS Produkte;
DROP TABLE IF EXISTS Kategorien;
DROP TABLE IF EXISTS Kunden;
DROP TABLE IF EXISTS Pruefungsleistungen;
DROP TABLE IF EXISTS Pruefungen;
DROP TABLE IF EXISTS Vorlesungsteilnahmen;
DROP TABLE IF EXISTS Vorlesungen;
DROP TABLE IF EXISTS Studenten;
DROP TABLE IF EXISTS Professoren;
DROP TABLE IF EXISTS Fachbereiche;
DROP TABLE IF EXISTS Gehaltszahlungen;
DROP TABLE IF EXISTS Mitarbeiter;
DROP TABLE IF EXISTS Abteilungen;
DROP TABLE IF EXISTS Projekte;
DROP TABLE IF EXISTS ProjektZuweisungen;

-- =====================================================
-- UNIVERSITÄTSSYSTEM
-- =====================================================

CREATE TABLE Fachbereiche (
    fachbereich_id INTEGER PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    gebaeude VARCHAR(50),
    budget DECIMAL(12, 2),
    gruendungsjahr INTEGER
);

CREATE TABLE Professoren (
    professor_id INTEGER PRIMARY KEY,
    vorname VARCHAR(50) NOT NULL,
    nachname VARCHAR(50) NOT NULL,
    fachbereich_id INTEGER,
    einstellungsdatum DATE,
    gehalt DECIMAL(10, 2),
    titel VARCHAR(50),
    FOREIGN KEY (fachbereich_id) REFERENCES Fachbereiche(fachbereich_id)
);

CREATE TABLE Studenten (
    student_id INTEGER PRIMARY KEY,
    matrikelnummer VARCHAR(20) UNIQUE NOT NULL,
    vorname VARCHAR(50) NOT NULL,
    nachname VARCHAR(50) NOT NULL,
    geburtsdatum DATE,
    fachbereich_id INTEGER,
    einschreibungsdatum DATE,
    email VARCHAR(100),
    semester INTEGER,
    FOREIGN KEY (fachbereich_id) REFERENCES Fachbereiche(fachbereich_id)
);

CREATE TABLE Vorlesungen (
    vorlesung_id INTEGER PRIMARY KEY,
    titel VARCHAR(150) NOT NULL,
    professor_id INTEGER,
    fachbereich_id INTEGER,
    credits INTEGER,
    semester VARCHAR(20),
    max_teilnehmer INTEGER,
    raum VARCHAR(50),
    FOREIGN KEY (professor_id) REFERENCES Professoren(professor_id),
    FOREIGN KEY (fachbereich_id) REFERENCES Fachbereiche(fachbereich_id)
);

CREATE TABLE Vorlesungsteilnahmen (
    teilnahme_id INTEGER PRIMARY KEY,
    student_id INTEGER,
    vorlesung_id INTEGER,
    anmeldedatum DATE,
    anwesenheit_prozent DECIMAL(5, 2),
    FOREIGN KEY (student_id) REFERENCES Studenten(student_id),
    FOREIGN KEY (vorlesung_id) REFERENCES Vorlesungen(vorlesung_id)
);

CREATE TABLE Pruefungen (
    pruefung_id INTEGER PRIMARY KEY,
    vorlesung_id INTEGER,
    datum DATE,
    dauer_minuten INTEGER,
    raum VARCHAR(50),
    max_punkte INTEGER,
    FOREIGN KEY (vorlesung_id) REFERENCES Vorlesungen(vorlesung_id)
);

CREATE TABLE Pruefungsleistungen (
    leistung_id INTEGER PRIMARY KEY,
    pruefung_id INTEGER,
    student_id INTEGER,
    note DECIMAL(3, 1),
    punkte INTEGER,
    versuch INTEGER DEFAULT 1,
    datum DATE,
    FOREIGN KEY (pruefung_id) REFERENCES Pruefungen(pruefung_id),
    FOREIGN KEY (student_id) REFERENCES Studenten(student_id)
);

-- =====================================================
-- UNTERNEHMENS-/HR-SYSTEM
-- =====================================================

CREATE TABLE Abteilungen (
    abteilung_id INTEGER PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    standort VARCHAR(100),
    budget DECIMAL(12, 2),
    anzahl_mitarbeiter INTEGER
);

CREATE TABLE Mitarbeiter (
    mitarbeiter_id INTEGER PRIMARY KEY,
    vorname VARCHAR(50) NOT NULL,
    nachname VARCHAR(50) NOT NULL,
    abteilung_id INTEGER,
    position VARCHAR(100),
    einstellungsdatum DATE,
    gehalt DECIMAL(10, 2),
    vorgesetzter_id INTEGER,
    geburtsdatum DATE,
    FOREIGN KEY (abteilung_id) REFERENCES Abteilungen(abteilung_id),
    FOREIGN KEY (vorgesetzter_id) REFERENCES Mitarbeiter(mitarbeiter_id)
);

CREATE TABLE Gehaltszahlungen (
    zahlung_id INTEGER PRIMARY KEY,
    mitarbeiter_id INTEGER,
    monat INTEGER,
    jahr INTEGER,
    grundgehalt DECIMAL(10, 2),
    bonus DECIMAL(10, 2),
    abzuege DECIMAL(10, 2),
    FOREIGN KEY (mitarbeiter_id) REFERENCES Mitarbeiter(mitarbeiter_id)
);

CREATE TABLE Projekte (
    projekt_id INTEGER PRIMARY KEY,
    name VARCHAR(150) NOT NULL,
    beschreibung TEXT,
    startdatum DATE,
    enddatum DATE,
    budget DECIMAL(12, 2),
    status VARCHAR(50),
    abteilung_id INTEGER,
    FOREIGN KEY (abteilung_id) REFERENCES Abteilungen(abteilung_id)
);

CREATE TABLE ProjektZuweisungen (
    zuweisung_id INTEGER PRIMARY KEY,
    projekt_id INTEGER,
    mitarbeiter_id INTEGER,
    rolle VARCHAR(100),
    stunden_pro_woche DECIMAL(5, 2),
    startdatum DATE,
    enddatum DATE,
    FOREIGN KEY (projekt_id) REFERENCES Projekte(projekt_id),
    FOREIGN KEY (mitarbeiter_id) REFERENCES Mitarbeiter(mitarbeiter_id)
);

-- =====================================================
-- E-COMMERCE SYSTEM
-- =====================================================

CREATE TABLE Kunden (
    kunde_id INTEGER PRIMARY KEY,
    vorname VARCHAR(50) NOT NULL,
    nachname VARCHAR(50) NOT NULL,
    email VARCHAR(100) UNIQUE,
    telefon VARCHAR(20),
    strasse VARCHAR(100),
    plz VARCHAR(10),
    stadt VARCHAR(50),
    land VARCHAR(50),
    registrierungsdatum DATE,
    geburtsdatum DATE,
    newsletter BOOLEAN DEFAULT FALSE
);

CREATE TABLE Kategorien (
    kategorie_id INTEGER PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    beschreibung TEXT,
    parent_kategorie_id INTEGER,
    FOREIGN KEY (parent_kategorie_id) REFERENCES Kategorien(kategorie_id)
);

CREATE TABLE Produkte (
    produkt_id INTEGER PRIMARY KEY,
    name VARCHAR(150) NOT NULL,
    beschreibung TEXT,
    kategorie_id INTEGER,
    preis DECIMAL(10, 2) NOT NULL,
    kosten DECIMAL(10, 2),
    hersteller VARCHAR(100),
    gewicht_kg DECIMAL(8, 3),
    verfuegbar BOOLEAN DEFAULT TRUE,
    eingefuehrt_am DATE,
    FOREIGN KEY (kategorie_id) REFERENCES Kategorien(kategorie_id)
);

CREATE TABLE Lagerbestand (
    lager_id INTEGER PRIMARY KEY,
    produkt_id INTEGER,
    standort VARCHAR(100),
    menge INTEGER DEFAULT 0,
    mindestbestand INTEGER DEFAULT 10,
    letztes_update DATE,
    FOREIGN KEY (produkt_id) REFERENCES Produkte(produkt_id)
);

CREATE TABLE Produktbewertungen (
    bewertung_id INTEGER PRIMARY KEY,
    produkt_id INTEGER,
    kunde_id INTEGER,
    bewertung INTEGER,
    kommentar TEXT,
    bewertungsdatum DATE,
    hilfreich_votes INTEGER DEFAULT 0,
    FOREIGN KEY (produkt_id) REFERENCES Produkte(produkt_id),
    FOREIGN KEY (kunde_id) REFERENCES Kunden(kunde_id)
);

CREATE TABLE Bestellungen (
    bestellung_id INTEGER PRIMARY KEY,
    kunde_id INTEGER,
    bestelldatum DATE,
    versanddatum DATE,
    lieferdatum DATE,
    status VARCHAR(50),
    gesamtbetrag DECIMAL(12, 2),
    versandkosten DECIMAL(8, 2),
    rabatt_prozent DECIMAL(5, 2) DEFAULT 0,
    FOREIGN KEY (kunde_id) REFERENCES Kunden(kunde_id)
);

CREATE TABLE Bestellpositionen (
    position_id INTEGER PRIMARY KEY,
    bestellung_id INTEGER,
    produkt_id INTEGER,
    menge INTEGER NOT NULL,
    einzelpreis DECIMAL(10, 2) NOT NULL,
    rabatt DECIMAL(8, 2) DEFAULT 0,
    FOREIGN KEY (bestellung_id) REFERENCES Bestellungen(bestellung_id),
    FOREIGN KEY (produkt_id) REFERENCES Produkte(produkt_id)
);

-- =====================================================
-- BEISPIELDATEN EINFÜGEN
-- =====================================================

-- Fachbereiche
INSERT INTO Fachbereiche VALUES
(1, 'Informatik', 'Gebäude A', 2500000.00, 1972),
(2, 'Mathematik', 'Gebäude B', 1800000.00, 1968),
(3, 'Physik', 'Gebäude C', 3200000.00, 1965),
(4, 'Wirtschaftswissenschaften', 'Gebäude D', 2100000.00, 1980),
(5, 'Elektrotechnik', 'Gebäude E', 2800000.00, 1975);

-- Professoren
INSERT INTO Professoren VALUES
(1, 'Thomas', 'Müller', 1, '2010-03-15', 85000.00, 'Prof. Dr.'),
(2, 'Anna', 'Schmidt', 1, '2012-09-01', 82000.00, 'Prof. Dr.'),
(3, 'Michael', 'Weber', 2, '2008-02-20', 88000.00, 'Prof. Dr.'),
(4, 'Julia', 'Wagner', 3, '2015-08-10', 79000.00, 'Prof. Dr.'),
(5, 'Peter', 'Becker', 4, '2011-01-05', 83000.00, 'Prof. Dr.'),
(6, 'Sarah', 'Koch', 2, '2013-11-12', 81000.00, 'Dr.'),
(7, 'David', 'Hoffmann', 1, '2016-04-18', 76000.00, 'Prof. Dr.'),
(8, 'Laura', 'Fischer', 5, '2014-07-22', 84000.00, 'Prof. Dr.'),
(9, 'Martin', 'Schulze', 1, '2009-06-30', 87000.00, 'Prof. Dr.'),
(10, 'Christina', 'Meyer', 4, '2017-03-25', 75000.00, 'Dr.');

-- Studenten
INSERT INTO Studenten VALUES
(1, 'MAT2021001', 'Max', 'Mustermann', '2002-05-12', 1, '2021-09-01', 'max.mustermann@uni.de', 7),
(2, 'MAT2021002', 'Lisa', 'Meier', '2001-08-23', 1, '2021-09-01', 'lisa.meier@uni.de', 7),
(3, 'MAT2020015', 'Tom', 'Schneider', '2000-11-30', 2, '2020-09-01', 'tom.schneider@uni.de', 9),
(4, 'MAT2022010', 'Emma', 'Bauer', '2003-02-14', 1, '2022-09-01', 'emma.bauer@uni.de', 5),
(5, 'MAT2021045', 'Felix', 'Schulz', '2001-07-19', 3, '2021-09-01', 'felix.schulz@uni.de', 7),
(6, 'MAT2020008', 'Sophie', 'Richter', '2000-04-05', 4, '2020-09-01', 'sophie.richter@uni.de', 9),
(7, 'MAT2022025', 'Leon', 'Klein', '2003-09-28', 1, '2022-09-01', 'leon.klein@uni.de', 5),
(8, 'MAT2021033', 'Mia', 'Wolf', '2002-01-17', 2, '2021-09-01', 'mia.wolf@uni.de', 7),
(9, 'MAT2020042', 'Noah', 'Schröder', '2000-12-22', 5, '2020-09-01', 'noah.schroeder@uni.de', 9),
(10, 'MAT2022007', 'Hannah', 'Neumann', '2003-06-11', 1, '2022-09-01', 'hannah.neumann@uni.de', 5),
(11, 'MAT2021018', 'Paul', 'Schwarz', '2001-03-25', 3, '2021-09-01', 'paul.schwarz@uni.de', 7),
(12, 'MAT2020029', 'Lena', 'Zimmermann', '2000-10-08', 2, '2020-09-01', 'lena.zimmermann@uni.de', 9),
(13, 'MAT2022014', 'Ben', 'Braun', '2003-04-02', 4, '2022-09-01', 'ben.braun@uni.de', 5),
(14, 'MAT2021051', 'Clara', 'Hoffmann', '2002-11-15', 1, '2021-09-01', 'clara.hoffmann@uni.de', 7),
(15, 'MAT2020036', 'Jonas', 'Krüger', '2000-08-29', 5, '2020-09-01', 'jonas.krueger@uni.de', 9),
(16, 'MAT2023005', 'Laura', 'Lange', '2004-03-18', 1, '2023-09-01', 'laura.lange@uni.de', 3),
(17, 'MAT2023012', 'Tim', 'Hartmann', '2004-07-22', 2, '2023-09-01', 'tim.hartmann@uni.de', 3),
(18, 'MAT2022030', 'Anna', 'Vogel', '2003-12-05', 3, '2022-09-01', 'anna.vogel@uni.de', 5),
(19, 'MAT2021062', 'Lukas', 'Werner', '2002-06-14', 4, '2021-09-01', 'lukas.werner@uni.de', 7),
(20, 'MAT2020051', 'Marie', 'Krause', '2000-09-27', 1, '2020-09-01', 'marie.krause@uni.de', 9),
(21, 'MAT2023018', 'Jan', 'Köhler', '2004-01-30', 5, '2023-09-01', 'jan.koehler@uni.de', 3),
(22, 'MAT2022041', 'Sophia', 'Ludwig', '2003-05-09', 2, '2022-09-01', 'sophia.ludwig@uni.de', 5),
(23, 'MAT2021075', 'Finn', 'Kraus', '2002-10-21', 1, '2021-09-01', 'finn.kraus@uni.de', 7),
(24, 'MAT2020063', 'Julia', 'König', '2000-02-16', 3, '2020-09-01', 'julia.koenig@uni.de', 9),
(25, 'MAT2023021', 'David', 'Herrmann', '2004-08-11', 4, '2023-09-01', 'david.herrmann@uni.de', 3);

-- Vorlesungen
INSERT INTO Vorlesungen VALUES
(1, 'Datenbanksysteme', 1, 1, 6, 'WS2024', 120, 'A101'),
(2, 'Algorithmen und Datenstrukturen', 2, 1, 8, 'WS2024', 100, 'A102'),
(3, 'Lineare Algebra I', 3, 2, 6, 'WS2024', 150, 'B201'),
(4, 'Analysis I', 6, 2, 8, 'WS2024', 140, 'B202'),
(5, 'Experimentalphysik I', 4, 3, 6, 'WS2024', 80, 'C301'),
(6, 'Mikroökonomie', 5, 4, 6, 'WS2024', 110, 'D101'),
(7, 'Web-Entwicklung', 7, 1, 5, 'SS2025', 90, 'A103'),
(8, 'Digitaltechnik', 8, 5, 6, 'WS2024', 70, 'E201'),
(9, 'Softwaretechnik', 1, 1, 6, 'SS2025', 100, 'A104'),
(10, 'Statistik', 3, 2, 5, 'SS2025', 120, 'B203'),
(11, 'Theoretische Informatik', 2, 1, 7, 'WS2024', 85, 'A105'),
(12, 'Betriebssysteme', 7, 1, 6, 'SS2025', 95, 'A106'),
(13, 'Makroökonomie', 10, 4, 6, 'SS2025', 100, 'D102'),
(14, 'Analysis II', 6, 2, 8, 'SS2025', 130, 'B204'),
(15, 'Programmierung in C', 9, 1, 5, 'WS2024', 110, 'A107');

-- Vorlesungsteilnahmen
INSERT INTO Vorlesungsteilnahmen VALUES
(1, 1, 1, '2024-09-15', 95.5),
(2, 1, 2, '2024-09-15', 88.0),
(3, 2, 1, '2024-09-16', 92.0),
(4, 2, 2, '2024-09-16', 96.5),
(5, 3, 3, '2024-09-17', 87.5),
(6, 3, 4, '2024-09-17', 91.0),
(7, 4, 1, '2024-09-18', 78.5),
(8, 4, 2, '2024-09-18', 85.0),
(9, 5, 5, '2024-09-19', 93.0),
(10, 6, 6, '2024-09-20', 89.5),
(11, 7, 1, '2024-09-21', 82.0),
(12, 8, 3, '2024-09-22', 90.5),
(13, 8, 4, '2024-09-22', 88.5),
(14, 9, 8, '2024-09-23', 94.0),
(15, 10, 1, '2024-09-24', 86.5),
(16, 11, 5, '2024-09-25', 79.0),
(17, 12, 3, '2024-09-26', 92.5),
(18, 12, 4, '2024-09-26', 95.0),
(19, 13, 6, '2024-09-27', 81.0),
(20, 14, 1, '2024-09-28', 97.5),
(21, 14, 2, '2024-09-28', 93.5),
(22, 15, 8, '2024-09-29', 88.0),
(23, 16, 1, '2024-09-30', 75.5),
(24, 17, 3, '2024-10-01', 84.0),
(25, 18, 5, '2024-10-02', 91.5),
(26, 19, 6, '2024-10-03', 87.0),
(27, 20, 1, '2024-10-04', 99.0),
(28, 20, 2, '2024-10-04', 96.0),
(29, 21, 8, '2024-10-05', 83.5),
(30, 22, 3, '2024-10-06', 89.0);

-- Prüfungen
INSERT INTO Pruefungen VALUES
(1, 1, '2025-02-15', 120, 'A101', 100),
(2, 2, '2025-02-18', 180, 'A102', 150),
(3, 3, '2025-02-20', 120, 'B201', 100),
(4, 4, '2025-02-22', 180, 'B202', 150),
(5, 5, '2025-02-25', 120, 'C301', 100),
(6, 6, '2025-02-27', 120, 'D101', 100),
(7, 8, '2025-03-01', 90, 'E201', 80),
(8, 11, '2025-03-03', 150, 'A105', 120),
(9, 15, '2025-03-05', 90, 'A107', 80);

-- Prüfungsleistungen
INSERT INTO Pruefungsleistungen VALUES
(1, 1, 1, 1.7, 85, 1, '2025-02-15'),
(2, 1, 2, 1.3, 92, 1, '2025-02-15'),
(3, 1, 4, 2.3, 75, 1, '2025-02-15'),
(4, 1, 7, 3.0, 65, 1, '2025-02-15'),
(5, 1, 10, 1.0, 98, 1, '2025-02-15'),
(6, 2, 1, 2.0, 110, 1, '2025-02-18'),
(7, 2, 2, 1.7, 125, 1, '2025-02-18'),
(8, 2, 4, 2.7, 95, 1, '2025-02-18'),
(9, 2, 14, 1.3, 135, 1, '2025-02-18'),
(10, 2, 20, 1.0, 148, 1, '2025-02-18'),
(11, 3, 3, 2.3, 72, 1, '2025-02-20'),
(12, 3, 8, 1.7, 83, 1, '2025-02-20'),
(13, 3, 12, 2.0, 78, 1, '2025-02-20'),
(14, 4, 3, 3.0, 68, 1, '2025-02-22'),
(15, 4, 8, 2.3, 95, 1, '2025-02-22'),
(16, 5, 5, 1.3, 91, 1, '2025-02-25'),
(17, 5, 11, 2.7, 67, 1, '2025-02-25'),
(18, 6, 6, 2.0, 79, 1, '2025-02-27'),
(19, 6, 13, 3.3, 58, 1, '2025-02-27'),
(20, 6, 19, 1.7, 84, 1, '2025-02-27'),
(21, 1, 7, 2.3, 72, 2, '2025-03-15'),
(22, 6, 13, 2.7, 68, 2, '2025-03-27');

-- Abteilungen
INSERT INTO Abteilungen VALUES
(1, 'IT & Entwicklung', 'München', 5000000.00, 45),
(2, 'Marketing', 'Berlin', 2500000.00, 28),
(3, 'Vertrieb', 'Hamburg', 3200000.00, 35),
(4, 'Personalwesen', 'München', 1800000.00, 15),
(5, 'Finanzen', 'Frankfurt', 2200000.00, 22),
(6, 'Produktion', 'Stuttgart', 4500000.00, 60),
(7, 'Forschung & Entwicklung', 'Dresden', 3800000.00, 32);

-- Mitarbeiter
INSERT INTO Mitarbeiter VALUES
(1, 'Andreas', 'Müller', 1, 'CTO', '2015-01-10', 125000.00, NULL, '1975-03-15'),
(2, 'Sabine', 'Schmidt', 2, 'Marketing Director', '2016-05-20', 95000.00, NULL, '1978-07-22'),
(3, 'Thomas', 'Meier', 3, 'Sales Director', '2014-09-15', 98000.00, NULL, '1972-11-08'),
(4, 'Petra', 'Weber', 4, 'HR Director', '2017-03-01', 88000.00, NULL, '1980-04-12'),
(5, 'Michael', 'Wagner', 5, 'CFO', '2013-11-12', 115000.00, NULL, '1970-09-25'),
(6, 'Klaus', 'Becker', 6, 'Production Manager', '2015-06-18', 92000.00, NULL, '1976-02-19'),
(7, 'Julia', 'Koch', 7, 'R&D Director', '2018-02-28', 105000.00, NULL, '1982-05-30'),
(8, 'Stefan', 'Hoffmann', 1, 'Senior Developer', '2017-08-15', 75000.00, 1, '1985-12-10'),
(9, 'Anna', 'Fischer', 1, 'DevOps Engineer', '2018-04-22', 72000.00, 1, '1987-06-18'),
(10, 'Martin', 'Schulz', 1, 'Frontend Developer', '2019-01-09', 68000.00, 1, '1990-08-22'),
(11, 'Laura', 'Wolf', 2, 'Marketing Manager', '2018-07-11', 65000.00, 2, '1986-10-05'),
(12, 'David', 'Schröder', 2, 'Social Media Manager', '2020-03-15', 52000.00, 2, '1991-01-28'),
(13, 'Sarah', 'Klein', 3, 'Sales Manager', '2017-10-20', 70000.00, 3, '1984-09-14'),
(14, 'Jan', 'Neumann', 3, 'Account Manager', '2019-05-08', 58000.00, 3, '1988-11-30'),
(15, 'Lisa', 'Zimmermann', 4, 'Recruiter', '2020-02-12', 48000.00, 4, '1992-03-07'),
(16, 'Max', 'Braun', 5, 'Financial Analyst', '2018-09-25', 62000.00, 5, '1989-07-16'),
(17, 'Emma', 'Schwarz', 5, 'Accountant', '2019-11-18', 55000.00, 5, '1990-12-21'),
(18, 'Felix', 'Richter', 6, 'Production Supervisor', '2016-04-14', 58000.00, 6, '1983-04-09'),
(19, 'Sophie', 'Krüger', 7, 'Research Scientist', '2019-08-01', 72000.00, 7, '1987-02-28'),
(20, 'Leon', 'Lange', 7, 'Lab Technician', '2020-06-10', 48000.00, 7, '1993-05-15');

-- Gehaltszahlungen
INSERT INTO Gehaltszahlungen VALUES
(1, 1, 1, 2025, 125000.00, 15000.00, 12500.00),
(2, 1, 2, 2025, 125000.00, 0.00, 12500.00),
(3, 2, 1, 2025, 95000.00, 8000.00, 9500.00),
(4, 3, 1, 2025, 98000.00, 10000.00, 9800.00),
(5, 5, 1, 2025, 115000.00, 20000.00, 11500.00),
(6, 8, 1, 2025, 75000.00, 5000.00, 7500.00),
(7, 8, 2, 2025, 75000.00, 0.00, 7500.00),
(8, 10, 1, 2025, 68000.00, 3000.00, 6800.00),
(9, 11, 1, 2025, 65000.00, 4000.00, 6500.00),
(10, 15, 1, 2025, 48000.00, 2000.00, 4800.00);

-- Projekte
INSERT INTO Projekte VALUES
(1, 'Cloud Migration', 'Migration aller Systeme in die Cloud', '2024-01-15', '2025-06-30', 1500000.00, 'In Progress', 1),
(2, 'Marketing Kampagne Q1', 'Neue Produkteinführung', '2025-01-01', '2025-03-31', 250000.00, 'Completed', 2),
(3, 'CRM System Upgrade', 'Upgrade des bestehenden CRM', '2024-09-01', '2025-04-30', 450000.00, 'In Progress', 3),
(4, 'Produktionsoptimierung', 'Effizienzsteigerung in der Produktion', '2024-06-01', '2025-12-31', 800000.00, 'In Progress', 6),
(5, 'KI-Forschungsprojekt', 'Entwicklung KI-basierter Lösungen', '2024-03-01', '2026-02-28', 2000000.00, 'In Progress', 7),
(6, 'Mobile App Development', 'Entwicklung einer Kunden-App', '2024-11-01', '2025-05-31', 600000.00, 'In Progress', 1);

-- Projekt-Zuweisungen
INSERT INTO ProjektZuweisungen VALUES
(1, 1, 1, 'Project Lead', 20.0, '2024-01-15', '2025-06-30'),
(2, 1, 8, 'Lead Developer', 40.0, '2024-01-15', '2025-06-30'),
(3, 1, 9, 'DevOps Lead', 35.0, '2024-01-15', '2025-06-30'),
(4, 2, 2, 'Campaign Manager', 30.0, '2025-01-01', '2025-03-31'),
(5, 2, 11, 'Marketing Specialist', 40.0, '2025-01-01', '2025-03-31'),
(6, 3, 3, 'Project Sponsor', 10.0, '2024-09-01', '2025-04-30'),
(7, 3, 13, 'Implementation Lead', 30.0, '2024-09-01', '2025-04-30'),
(8, 4, 6, 'Project Manager', 25.0, '2024-06-01', '2025-12-31'),
(9, 5, 7, 'Research Lead', 35.0, '2024-03-01', '2026-02-28'),
(10, 5, 19, 'Senior Researcher', 40.0, '2024-03-01', '2026-02-28'),
(11, 6, 1, 'Technical Advisor', 10.0, '2024-11-01', '2025-05-31'),
(12, 6, 10, 'Frontend Lead', 40.0, '2024-11-01', '2025-05-31');

-- Kunden
INSERT INTO Kunden VALUES
(1, 'Hans', 'Maier', 'hans.maier@email.de', '0171-1234567', 'Hauptstraße 10', '80331', 'München', 'Deutschland', '2023-01-15', '1985-03-20', TRUE),
(2, 'Maria', 'Schneider', 'maria.schneider@email.de', '0172-2345678', 'Bergstraße 22', '10115', 'Berlin', 'Deutschland', '2023-02-20', '1990-07-14', TRUE),
(3, 'Peter', 'Fischer', 'peter.fischer@email.de', '0173-3456789', 'Seestraße 5', '20095', 'Hamburg', 'Deutschland', '2023-03-10', '1978-11-28', FALSE),
(4, 'Sandra', 'Weber', 'sandra.weber@email.de', '0174-4567890', 'Waldweg 18', '50667', 'Köln', 'Deutschland', '2023-04-05', '1982-05-09', TRUE),
(5, 'Michael', 'Meyer', 'michael.meyer@email.de', '0175-5678901', 'Kirchplatz 3', '70173', 'Stuttgart', 'Deutschland', '2023-05-12', '1995-09-17', FALSE),
(6, 'Julia', 'Wagner', 'julia.wagner@email.de', '0176-6789012', 'Marktstraße 12', '60311', 'Frankfurt', 'Deutschland', '2023-06-18', '1988-12-03', TRUE),
(7, 'Thomas', 'Becker', 'thomas.becker@email.de', '0177-7890123', 'Gartenweg 7', '90402', 'Nürnberg', 'Deutschland', '2023-07-22', '1976-02-25', FALSE),
(8, 'Anna', 'Schulz', 'anna.schulz@email.de', '0178-8901234', 'Lindenallee 15', '01067', 'Dresden', 'Deutschland', '2023-08-30', '1992-06-11', TRUE),
(9, 'Stefan', 'Koch', 'stefan.koch@email.de', '0179-9012345', 'Bahnhofstraße 9', '04109', 'Leipzig', 'Deutschland', '2023-09-14', '1980-10-19', FALSE),
(10, 'Lisa', 'Hoffmann', 'lisa.hoffmann@email.de', '0170-0123456', 'Dorfstraße 21', '30159', 'Hannover', 'Deutschland', '2023-10-08', '1987-04-07', TRUE),
(11, 'Martin', 'Schäfer', 'martin.schaefer@email.de', '0171-1122334', 'Parkstraße 4', '28195', 'Bremen', 'Deutschland', '2023-11-25', '1991-08-22', TRUE),
(12, 'Sabine', 'Krause', 'sabine.krause@email.de', '0172-2233445', 'Schulweg 11', '45127', 'Essen', 'Deutschland', '2023-12-03', '1984-01-30', FALSE),
(13, 'Frank', 'Schmitt', 'frank.schmitt@email.de', '0173-3344556', 'Birkenweg 8', '68159', 'Mannheim', 'Deutschland', '2024-01-17', '1979-07-15', TRUE),
(14, 'Karin', 'Zimmermann', 'karin.zimmermann@email.de', '0174-4455667', 'Rosenstraße 13', '86150', 'Augsburg', 'Deutschland', '2024-02-21', '1986-11-28', FALSE),
(15, 'Wolfgang', 'Braun', 'wolfgang.braun@email.de', '0175-5566778', 'Eichenweg 6', '76133', 'Karlsruhe', 'Deutschland', '2024-03-09', '1975-03-12', TRUE);

-- Kategorien
INSERT INTO Kategorien VALUES
(1, 'Elektronik', 'Elektronische Geräte und Zubehör', NULL),
(2, 'Computer & Tablets', 'Computer, Laptops und Tablets', 1),
(3, 'Smartphones', 'Mobiltelefone und Zubehör', 1),
(4, 'Audio', 'Kopfhörer, Lautsprecher, etc.', 1),
(5, 'Haushalt', 'Haushaltsgeräte und Zubehör', NULL),
(6, 'Küchengeräte', 'Elektrische Küchenhelfer', 5),
(7, 'Reinigung', 'Staubsauger und Reinigungsgeräte', 5),
(8, 'Sport & Freizeit', 'Sportartikel und Freizeitprodukte', NULL),
(9, 'Fitness', 'Fitnessgeräte und Zubehör', 8),
(10, 'Outdoor', 'Camping und Outdoor-Ausrüstung', 8);

-- Produkte
INSERT INTO Produkte VALUES
(1, 'Laptop ProBook 450', 'High-Performance Business Laptop', 2, 1299.99, 850.00, 'TechCorp', 2.1, TRUE, '2023-03-15'),
(2, 'Smartphone Galaxy X20', '6.5 Zoll OLED Display', 3, 899.99, 550.00, 'MobileTech', 0.19, TRUE, '2023-06-20'),
(3, 'Wireless Kopfhörer Premium', 'Noise-Cancelling Bluetooth Kopfhörer', 4, 249.99, 120.00, 'AudioPro', 0.28, TRUE, '2023-01-10'),
(4, 'Tablet MediaPad 10', '10 Zoll Tablet mit Stift', 2, 449.99, 250.00, 'TechCorp', 0.48, TRUE, '2023-04-22'),
(5, 'Kaffeemaschine Deluxe', 'Vollautomatische Kaffeemaschine', 6, 799.99, 420.00, 'HomeAppliances', 8.5, TRUE, '2022-11-05'),
(6, 'Staubsauger Roboter R500', 'Intelligenter Saugroboter mit App-Steuerung', 7, 399.99, 180.00, 'CleanTech', 3.2, TRUE, '2023-02-14'),
(7, 'Fitness-Tracker Band 5', 'Wasserdichter Aktivitätstracker', 9, 79.99, 35.00, 'SportTech', 0.024, TRUE, '2023-05-30'),
(8, 'Bluetooth Lautsprecher Mega', 'Tragbarer Outdoor-Lautsprecher', 4, 129.99, 55.00, 'AudioPro', 0.82, TRUE, '2023-03-08'),
(9, 'Gaming Laptop X-Force', 'High-End Gaming Notebook', 2, 1899.99, 1200.00, 'GamerTech', 2.8, TRUE, '2023-07-12'),
(10, 'Smartwatch Pro 3', 'Fitness und Health Tracking', 3, 349.99, 175.00, 'MobileTech', 0.052, TRUE, '2023-04-18'),
(11, 'Küchenmaschine Chef 2000', 'Multifunktionale Küchenmaschine', 6, 299.99, 150.00, 'HomeAppliances', 5.5, TRUE, '2022-10-20'),
(12, 'Yogamatte Premium', 'Rutschfeste Übungsmatte', 9, 49.99, 18.00, 'FitnessPlus', 1.2, TRUE, '2023-01-25'),
(13, 'Camping Zelt Family 4', '4-Personen Familienzelt', 10, 199.99, 95.00, 'OutdoorPro', 6.8, TRUE, '2023-02-28'),
(14, 'Externe SSD 1TB', 'Schnelle tragbare SSD', 2, 149.99, 75.00, 'DataStore', 0.095, TRUE, '2023-06-05'),
(15, 'Handstaubsauger Compact', 'Kabelloser Handstaubsauger', 7, 89.99, 42.00, 'CleanTech', 1.1, TRUE, '2023-03-22'),
(16, 'Wasserkocher Express', '1.7L Schnellwasserkocher', 6, 39.99, 18.00, 'HomeAppliances', 1.0, TRUE, '2022-09-15'),
(17, 'Laptop-Tasche Professional', 'Gepolsterte Business-Tasche', 2, 59.99, 25.00, 'AccessPro', 0.65, TRUE, '2023-01-12'),
(18, 'USB-C Hub 7-in-1', 'Multifunktionaler USB-C Adapter', 2, 44.99, 20.00, 'TechConnect', 0.12, TRUE, '2023-05-08'),
(19, 'Laufband Pro Runner', 'Elektrisches Laufband', 9, 899.99, 520.00, 'FitnessPlus', 65.0, TRUE, '2023-04-10'),
(20, 'Schlafsack Winter Warm', 'Schlafsack bis -10°C', 10, 79.99, 38.00, 'OutdoorPro', 1.8, TRUE, '2023-01-30');

-- Lagerbestand
INSERT INTO Lagerbestand VALUES
(1, 1, 'München', 45, 10, '2025-02-01'),
(2, 1, 'Berlin', 32, 10, '2025-02-01'),
(3, 2, 'München', 128, 20, '2025-02-02'),
(4, 2, 'Hamburg', 95, 20, '2025-02-02'),
(5, 3, 'München', 67, 15, '2025-02-01'),
(6, 4, 'Berlin', 41, 10, '2025-02-03'),
(7, 5, 'München', 23, 5, '2025-02-01'),
(8, 6, 'Hamburg', 56, 15, '2025-02-02'),
(9, 7, 'München', 189, 30, '2025-02-04'),
(10, 8, 'Berlin', 73, 20, '2025-02-03'),
(11, 9, 'München', 18, 8, '2025-02-01'),
(12, 10, 'Hamburg', 92, 25, '2025-02-02'),
(13, 11, 'München', 34, 10, '2025-02-01'),
(14, 12, 'Berlin', 145, 30, '2025-02-05'),
(15, 13, 'München', 27, 8, '2025-02-02'),
(16, 14, 'Hamburg', 78, 20, '2025-02-03'),
(17, 15, 'München', 61, 15, '2025-02-04'),
(18, 16, 'Berlin', 112, 25, '2025-02-02'),
(19, 17, 'München', 54, 15, '2025-02-01'),
(20, 18, 'Hamburg', 98, 20, '2025-02-03');

-- Produktbewertungen
INSERT INTO Produktbewertungen VALUES
(1, 1, 1, 5, 'Hervorragender Laptop für die Arbeit!', '2024-05-15', 12),
(2, 1, 3, 4, 'Gutes Gerät, etwas schwer', '2024-06-20', 5),
(3, 2, 2, 5, 'Bestes Smartphone das ich je hatte', '2024-07-10', 23),
(4, 2, 5, 4, 'Sehr gut, Akku könnte besser sein', '2024-07-22', 8),
(5, 3, 4, 5, 'Perfekter Klang, super Noise-Cancelling', '2024-04-18', 31),
(6, 3, 6, 5, 'Jeden Euro wert!', '2024-05-03', 15),
(7, 5, 7, 4, 'Macht tollen Kaffee, etwas laut', '2024-01-20', 9),
(8, 6, 8, 5, 'Reinigt perfekt, sehr zufrieden', '2024-03-12', 18),
(9, 7, 9, 3, 'OK für den Preis, Display könnte besser sein', '2024-06-25', 4),
(10, 8, 10, 5, 'Super Sound für unterwegs', '2024-04-30', 21),
(11, 9, 1, 5, 'Gaming-Monster! Läuft alles flüssig', '2024-08-15', 27),
(12, 10, 2, 4, 'Tolle Smartwatch, viele Funktionen', '2024-05-28', 11),
(13, 12, 11, 5, 'Perfekt für Yoga', '2024-02-14', 6),
(14, 13, 12, 4, 'Gutes Zelt, schneller Aufbau', '2024-03-22', 8),
(15, 14, 13, 5, 'Sehr schnelle SSD', '2024-07-08', 14);

-- Bestellungen
INSERT INTO Bestellungen VALUES
(1, 1, '2024-05-10', '2024-05-12', '2024-05-15', 'Geliefert', 1349.98, 4.99, 0),
(2, 2, '2024-07-05', '2024-07-07', '2024-07-10', 'Geliefert', 899.99, 0.00, 0),
(3, 3, '2024-06-18', '2024-06-20', '2024-06-23', 'Geliefert', 2149.98, 4.99, 5),
(4, 4, '2024-04-12', '2024-04-14', '2024-04-17', 'Geliefert', 599.98, 4.99, 0),
(5, 5, '2024-07-20', '2024-07-22', '2024-07-25', 'Geliefert', 899.99, 4.99, 0),
(6, 6, '2024-05-01', '2024-05-03', '2024-05-06', 'Geliefert', 799.99, 0.00, 0),
(7, 7, '2024-01-15', '2024-01-17', '2024-01-20', 'Geliefert', 1099.98, 4.99, 10),
(8, 8, '2024-03-10', '2024-03-12', '2024-03-15', 'Geliefert', 399.99, 4.99, 0),
(9, 9, '2024-06-22', '2024-06-24', '2024-06-27', 'Geliefert', 209.97, 4.99, 0),
(10, 10, '2024-04-28', '2024-04-30', '2024-05-03', 'Geliefert', 259.98, 4.99, 0),
(11, 1, '2024-08-10', '2024-08-12', '2024-08-15', 'Geliefert', 1899.99, 0.00, 0),
(12, 11, '2024-02-10', '2024-02-12', '2024-02-15', 'Geliefert', 49.99, 4.99, 0),
(13, 12, '2024-03-18', '2024-03-20', '2024-03-23', 'Geliefert', 199.99, 4.99, 0),
(14, 13, '2024-07-03', '2024-07-05', '2024-07-08', 'Geliefert', 149.99, 4.99, 0),
(15, 14, '2024-04-08', NULL, NULL, 'In Bearbeitung', 89.99, 4.99, 0),
(16, 15, '2025-01-12', '2025-01-14', '2025-01-17', 'Geliefert', 339.97, 4.99, 0),
(17, 2, '2025-02-01', '2025-02-03', NULL, 'Versandt', 494.98, 4.99, 0),
(18, 5, '2025-02-05', NULL, NULL, 'In Bearbeitung', 979.98, 4.99, 0),
(19, 8, '2025-01-28', '2025-01-30', '2025-02-02', 'Geliefert', 129.99, 4.99, 0),
(20, 10, '2025-02-06', NULL, NULL, 'In Bearbeitung', 2249.98, 0.00, 5);

-- Bestellpositionen
INSERT INTO Bestellpositionen VALUES
(1, 1, 1, 1, 1299.99, 0),
(2, 1, 17, 1, 59.99, 10.00),
(3, 2, 2, 1, 899.99, 0),
(4, 3, 1, 1, 1299.99, 0),
(5, 3, 4, 1, 449.99, 0),
(6, 3, 14, 1, 149.99, 0),
(7, 3, 18, 2, 44.99, 0),
(8, 4, 3, 2, 249.99, 0),
(9, 4, 8, 1, 129.99, 30.00),
(10, 5, 2, 1, 899.99, 0),
(11, 6, 5, 1, 799.99, 0),
(12, 7, 5, 1, 799.99, 0),
(13, 7, 11, 1, 299.99, 0),
(14, 8, 6, 1, 399.99, 0),
(15, 9, 7, 1, 79.99, 0),
(16, 9, 8, 1, 129.99, 0),
(17, 10, 3, 1, 249.99, 0),
(18, 10, 18, 1, 44.99, 35.00),
(19, 11, 9, 1, 1899.99, 0),
(20, 12, 12, 1, 49.99, 0),
(21, 13, 13, 1, 199.99, 0),
(22, 14, 14, 1, 149.99, 0),
(23, 15, 15, 1, 89.99, 0),
(24, 16, 16, 3, 39.99, 0),
(25, 16, 18, 5, 44.99, 0),
(26, 17, 4, 1, 449.99, 0),
(27, 17, 18, 1, 44.99, 0),
(28, 18, 19, 1, 899.99, 0),
(29, 18, 7, 1, 79.99, 0),
(30, 19, 8, 1, 129.99, 0),
(31, 20, 1, 1, 1299.99, 0),
(32, 20, 9, 1, 1899.99, 0),
(33, 20, 14, 1, 149.99, 100.00);
