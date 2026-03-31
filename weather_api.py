import requests
import time
import json
from config import API_KEY, BASE_URL, CACHE_FILE, CACHE_EXPIRY

def load_cache():
    try:
        with open(CACHE_FILE, "r") as f:
            return json.load(f)
    except:
        return {}

def save_cache(cache):
    with open(CACHE_FILE, "w") as f:
        json.dump(cache, f)

def get_cached(key):
    cache = load_cache()
    if key in cache:
        age = time.time() - cache[key]['time']
        if age < CACHE_EXPIRY:
            return cache[key]['data'], int(age)
    return None, None

def set_cache(key, data):
    cache = load_cache()
    cache[key] = {"data": data, "time": time.time()}
    save_cache(cache)

def get_weather(city):
    key = f"weather_{city}"
    cached, age = get_cached(key)

    if cached:
        return cached, True, age

    url = f"{BASE_URL}/weather"
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    response = requests.get(url, params=params, timeout=5)

    if response.status_code != 200:
        error = response.json()
        raise Exception(error.get("message", "API error"))

    data = response.json()
    set_cache(key, data)

    return data, False, 0


def get_forecast(city):
    url = f"{BASE_URL}/forecast"
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    response = requests.get(url, params=params, timeout=5)

    if response.status_code != 200:
        error = response.json()
        raise Exception(error.get("message", "Forecast error"))

    return response.json()