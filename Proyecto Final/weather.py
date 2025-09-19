from typing import Dict, List, Tuple
import requests
from tabulate import tabulate  
GEOCODE_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"

def checkCityName(raw_input: str) -> str:
    if not isinstance(raw_input, str):
        raise ValueError("Expected city name as a string.")
    
    city = raw_input.strip()
    if not city:
        raise ValueError("City name can't be empty.")
    
    return city

def Comfort(tmax: float, rain: int) -> str:
    if rain >= 60:
        return "Rainy"
    if tmax >= 30:
        return "Hot"
    if tmax <= 8:
        return "Cold"
    return "Mild"

def tableRows(daily_data: Dict) -> Tuple[List[str], List[List[str]]]:
    headers = ["Date", "Tmin", "Tmax", "Rain", "Note"]
    rows = []

    for i in range(3):
        date = daily_data["time"][i]
        min_temp = daily_data["temperature_2m_min"][i]
        max_temp = daily_data["temperature_2m_max"][i]
        rainChance = daily_data["precipitation_probability_max"][i]

        note = Comfort(max_temp, int(rainChance))

        row = [
            date,
            f"{min_temp:.1f}°C",
            f"{max_temp:.1f}°C",
            f"{int(rainChance)}%",
            note
        ]
        rows.append(row)
    
    return headers, rows

def getCoordinates(city: str) -> Tuple[float, float, str]:
    response = requests.get(
        GEOCODE_URL,
        params={"name": city, "count": 1},
        timeout=10
    )
    response.raise_for_status()
    results = response.json().get("results")
    
    if not results:
        raise ValueError("No coordinates found for that city.")
    match = results[0]
    return (
        match["latitude"],
        match["longitude"],
        match.get("name", city)
    )

def fetchForecast(lat: float, lon: float) -> Dict:
    payload = {
        "latitude": lat,"longitude": lon,"daily": "temperature_2m_max,temperature_2m_min,precipitation_probability_max","forecast_days": 3,
        "timezone": "auto"
    }
    res = requests.get(FORECAST_URL, params=payload, timeout=10)
    res.raise_for_status()
    forecast_json = res.json()
    return forecast_json["daily"]

def main():
    print("Welcome to your favorite weather app ☁️\n")

    try:
        raw_city = input("Enter a city name: ")
        city_clean = checkCityName(raw_city)
        lat, lon, nice_name = getCoordinates(city_clean)
        forecast = fetchForecast(lat, lon)
        headers, table_rows = tableRows(forecast)

    except Exception as err:

        print(f"\n⚠️  Something went wrong: {err}")
        return

    print(f"\n3-Day Forecast · {nice_name} (lat {lat:.2f}, lon {lon:.2f})\n")
    print(tabulate(table_rows, headers=headers, tablefmt="fancy_grid"))

if __name__ == "__main__":
    main()
