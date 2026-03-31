from weather_api import get_weather, get_forecast
from weather_parser import parse_current, parse_forecast
from weather_display import display

# 🌍 Auto location (optional)
def get_default_city():
    return "London"

def main():
    city = get_default_city()

    while True:
        try:
            data, cached, age = get_weather(city)
            forecast_data = get_forecast(city)

            parsed = parse_current(data)
            forecast = parse_forecast(forecast_data)

            display(parsed, forecast, cached, age)

        except Exception as e:
            print("❌ Error:", e)
            print("💡 Try format: London or Pune,IN")

        print("\nCommands: search | refresh | quit")
        cmd = input("Command: ").lower()

        if cmd == "search":
            city_input = input("Enter city (e.g., London or Pune,IN): ")

            if not city_input.strip():
                print("❌ Invalid input")
            else:
                city = city_input.strip()

        elif cmd == "refresh":
            continue

        elif cmd == "quit":
            break

        else:
            print("Invalid command")

if __name__ == "__main__":
    main()