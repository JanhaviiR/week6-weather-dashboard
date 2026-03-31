def icon_map(cond):
    return {
        "Clear": "☀️",
        "Clouds": "☁️",
        "Rain": "🌧️",
        "Snow": "❄️"
    }.get(cond, "🌡️")

def display(data, forecast, cached, age):
    print("\n🌤️  WEATHER DASHBOARD")
    print("="*23)

    print(f"\n📍 Current Location: {data['city']}, {data['country']}")
    print(f"🕐 Last Updated: {data['updated']}")

    print("\nCurrent Weather:")
    print("────────────────")
    print(f"Temperature:   {data['temp']}°C (Feels like: {data['feels']}°C)")
    print(f"Conditions:    {data['condition']} {icon_map(data['icon'])}")
    print(f"Humidity:      {data['humidity']}%")
    print(f"Wind:          {data['wind_speed']} km/h from {data['wind_dir']}")
    print(f"Pressure:      {data['pressure']} hPa")
    print(f"Visibility:    {data['visibility']} km")
    print(f"Sunrise:       {data['sunrise']}")
    print(f"Sunset:        {data['sunset']}")

    print("\n5-Day Forecast:")
    print("───────────────")
    for day in forecast:
        print(f"{day['date']}:  {icon_map(day['condition'])}   "
              f"{day['temp_max']}°C / {day['temp_min']}°C  "
              f"(Humidity: {day['humidity']}%)")

    if cached:
        print(f"\nAPI Status: Using cached data ({age} seconds old)")
    else:
        print("\nAPI Status: Live data")

    print("\nType 'refresh' to update, 'search' for new city, or 'quit' to exit:")