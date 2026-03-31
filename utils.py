import json
from config import FAV_FILE

def load_favorites():
    try:
        with open(FAV_FILE, "r") as f:
            return json.load(f)
    except:
        return []

def save_favorites(favs):
    with open(FAV_FILE, "w") as f:
        json.dump(favs, f)

def add_favorite(city):
    favs = load_favorites()
    if city not in favs:
        favs.append(city)
        save_favorites(favs)

def export_to_csv(data, forecast):
    import csv
    with open("weather_export.csv", "w", newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["City", data["city"]])
        writer.writerow(["Temperature", data["temp"]])
        writer.writerow([])
        writer.writerow(["Forecast"])
        for d in forecast:
            writer.writerow([d["date"], d["temp"], d["condition"]])