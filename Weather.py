import tkinter as tk
import requests

def get_weather():
    city = city_entry.get()
    if city == "":
        weather_info.config(text="Please enter a city name.")
        return

    api_key = "your_api_key"  
    url = url = f"http://api.weatherapi.com/v1/current.json?key={api_key}&q={city}"

    try:
        response = requests.get(url)
        data = response.json()

        if data["cod"] != 200:
            weather_info.config(text=f"City not found: {city}")
        else:
            temp = data["main"]["temp"]
            description = data["weather"][0]["description"]
            humidity = data["main"]["humidity"]
            wind = data["wind"]["speed"]

            result = f"City: {city.title()}\nTemperature: {temp}°C\nDescription: {description}\nHumidity: {humidity}%\nWind Speed: {wind} m/s"
            weather_info.config(text=result)
    except Exception as e:
        weather_info.config(text="Error fetching data.")


root = tk.Tk()
root.title("Weather App")
root.geometry("350x350")
root.configure(bg="lightblue")

heading = tk.Label(root, text="Weather Info", font=("Arial", 18, "bold"), bg="lightblue")
heading.pack(pady=10)

city_entry = tk.Entry(root, font=("Arial", 14), justify="center", width=25)
city_entry.pack(pady=10)

search_btn = tk.Button(root, text="Get Weather", font=("Arial", 14), bg="#4caf50", fg="white", command=get_weather)
search_btn.pack(pady=10)

weather_info = tk.Label(root, text="", font=("Arial", 12), bg="lightblue", justify="left")
weather_info.pack(pady=20)

root.mainloop()
