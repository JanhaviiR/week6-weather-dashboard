from datetime import datetime

def get_wind_direction(deg):
    directions = ["N","NE","E","SE","S","SW","W","NW"]
    return directions[int((deg + 22.5)/45) % 8]

def parse_current(data):
    return {
        "city": data["name"],
        "country": data["sys"]["country"],
        "temp": round(data["main"]["temp"]),
        "feels": round(data["main"]["feels_like"]),
        "humidity": data["main"]["humidity"],
        "pressure": data["main"]["pressure"],
        "visibility": data.get("visibility", 0) // 1000,
        "wind_speed": int(data["wind"]["speed"] * 3.6),
        "wind_dir": get_wind_direction(data["wind"].get("deg", 0)),
        "condition": data["weather"][0]["description"].title(),
        "icon": data["weather"][0]["main"],
        "sunrise": datetime.fromtimestamp(data["sys"]["sunrise"]).strftime("%H:%M"),
        "sunset": datetime.fromtimestamp(data["sys"]["sunset"]).strftime("%H:%M"),
        "updated": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

def parse_forecast(data):
    forecast = []
    for item in data["list"][::8]:
        forecast.append({
            "date": datetime.strptime(item["dt_txt"], "%Y-%m-%d %H:%M:%S").strftime("%a %d %b"),
            "temp_max": round(item["main"]["temp_max"]),
            "temp_min": round(item["main"]["temp_min"]),
            "humidity": item["main"]["humidity"],
            "condition": item["weather"][0]["main"]
        })
    return forecast