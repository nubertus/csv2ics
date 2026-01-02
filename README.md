# csv2ics

André Nuber, Jan 2026

Das vorliegende Programm wandelt die Agenda, die als csv-Datei aus NESA exportiert wurde, in eine ics-Datei um, die als Kalender (z. B. in Google oder Proton Calendar) importiert werden kann.

## Voraussetzungen

- [ ] Python 3
- [ ] Python Packages `pandas`, `ics`, `datetime` und `pytz`

## Verwendung

### NESA

Aus NESA zuerst die gewünschten Daten exportieren: 

1. Menü -> mein schulNetz -> Einstellungen -> Anzeige Terminliste -> gewünschte Termine auswählen -> ERFASSEN
2. Agenda -> Terminliste -> Liste mit Suchtext filtern -> 1-25 -> Ganze Liste zeigen -> Daten exportieren -> Angezeigte Datensätze -> CSV Export
   
### csv2ics

1. Benötigte Installationen vornehmen (siehe Voraussetzungen)
2. Ganz oben unter "Einstellungen" die Pfade zu Input- und Output-Dateien anpassen
3. Programm ausführen

### Google / Proton Calendar

1. Erstelle einen neuen Kalender
2. Importieren / Exportieren -> Datei von meinem Computer auswählen
3. Neuen Kalender auswählen
4. Termine im Griff haben :-)

## Limitierungen

- Wenn NESA seine Formatierung anpasst, dann geht das Programmieren von vorne los. 
- Wenn ein Termin nur eine Start- oder Endzeit enthält, werden beide gleichgesetzt. 
- Wenn ein Termin weder Start- noch Endzeit enthält, werden beide auf 09:00 gesetzt. 