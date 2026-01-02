import pandas as pd
from ics import Calendar, Event
from datetime import datetime
import pytz

# Einstellungen
CSV_DATEI = "beispiel.csv"
ICS_DATEI = "calendar_nesa.ics"
ZEITZONE = "Europe/Zurich"

class Date: 
    def __init__(self, date_csv, time_csv): # default time, falls das Feld leer ist
        self.day = int(date_csv[4:6])
        self.month = int(date_csv[7:9])
        self.year = int(date_csv[10:])
        self.hour = int(time_csv[0:2])
        self.minute = int(time_csv[3:])
    
    def __str__(self):
        return f"{self.year}-{self.month:02d}-{self.day:02d} {self.hour:02d}:{self.minute:02d}"
    
    def datetime(self):
        return datetime(self.year, self.month, self.day, self.hour, self.minute)

if __name__ == "__main__":

    # CSV lesen
    print("... CSV lesen ...")
    df = pd.read_csv(CSV_DATEI, sep=';')
    df.columns = df.columns.str.replace('"', '')

    # Kalender aufsetzen
    print("... Kalender aufsetzen ...")
    c = Calendar()

    zurich_tz = pytz.timezone(ZEITZONE)

    for i, row in df.iterrows():
        e = Event()
        e.name = row["Beschreibung"]
        if pd.notna(row["von"]):
            starttime = Date(row["Datum von"], row["von"])
        elif pd.notna(row["bis"]):
            starttime = Date(row["Datum von"], row["bis"])
        else:
            starttime = Date(row["Datum von"], "09:00")
        e.begin = zurich_tz.localize(starttime.datetime())
        if pd.notna(row["bis"]):
            endtime = Date(row["Datum bis"], row["bis"])
        elif pd.notna(row["von"]):
            endtime = Date(row["Datum bis"], row["von"])
        else: 
            endtime = Date(row["Datum bis"], "09:00")
        e.end = zurich_tz.localize(endtime.datetime())
        if pd.notna(row["Ort"]):
            e.location = row["Ort"]
        
        c.events.add(e)

    print(f"... {len(c.events)} Termine gefunden ...")

    # ICS schreiben
    print("... ICS schreiben ...")
    with open(ICS_DATEI, 'w') as ics_file:
        ics_file.writelines(c.serialize_iter())

    print("... fertig!")

