import os
import requests
from datetime import datetime

# Basis-URL
BASE = "https://example.de/files/s0/tiles"

# Zielverzeichnis im Shared Folder mit Zeitstempel
timestamp = datetime.now().strftime("%Y.%m.%d-%H.%M.%S")
target_dir = f"/shared/downloads/{timestamp}"
os.makedirs(target_dir, exist_ok=True)

# Bereiche einstellen
START_I, END_I = 1094, 1103
START_J, END_J = 662, 676

# Download-Schleifen
for i in range(START_I, END_I + 1):
    for j in range(START_J, END_J + 1):
        url = f"{BASE}/{i}/{j}.png"
        filename = f"{i}-{j}.png"
        path = os.path.join(target_dir, filename)

        try:
            r = requests.get(url, timeout=15)
            r.raise_for_status()
            with open(path, "wb") as f:
                f.write(r.content)
            print(f"✔ {filename} gespeichert")
        except Exception as e:
            print(f"⚠ Fehler bei {url}: {e}")

print(f"\nAlle Downloads fertig. Dateien liegen in: {target_dir}")
