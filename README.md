# Weather 🌦️
#### Video Demo: https://youtu.be/qfyElDZ5Ybw

---

### Introduction

This is my final project for CS50, and it's called **MyWeatherCLI** — a small terminal app that shows you the weather forecast for the next 3 days in any city you type.

At first, I wasn’t really sure what to build... I wanted something simple but real, something I might actually use. I thought about a to-do list app or even a quiz game, but eventually I settled on this weather tool because I often check the forecast before heading out, and I figured: “Why not make that process faster and more fun?”

---

### What it does

You run the script, type a city, and boom — you get a clean 3-day weather forecast.
The output includes:

- the date
- minimum and maximum temperatures
- chance of rain
- and a little note like *Hot*, *Cold*, or *Rainy*

I kept the logic pretty straightforward — if it’s above 30°C, it’s hot; below 8°C, it’s cold; and if rain probability is above 60%, it’s rainy. Otherwise, we call it *Mild*.

---

### How it works

- The user types in a city name.
- The script uses the Open-Meteo API to find the coordinates of the city.
- Then it gets the 3-day forecast using those coordinates.
- I format everything into a nice table with `tabulate`.

I debated whether to build this using a more complex setup — maybe storing city data locally or handling more detailed weather fields like humidity or wind speed.
But I decided to keep it minimal and focused. Too many features would've made it messier than it needed to be.

---

### File overview

- `main.py`: This is where everything happens — input, validation, API calls, and output.
- `test_weather.py`: I wrote some basic tests just to make sure the input-checking and logic for the weather notes work correctly.
- `requirements.txt`: Lists the libraries I used (`requests`, `tabulate`, and `pytest`).
- `README.md`: The file you’re reading right now.

---

### A sample output

Here's an example of what you see in the terminal:

