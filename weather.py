import requests
APIkey = "6f30ef397f5311f395a282f9f5060955"
Base_url = "http://api.openweathermap.org/data/2.5/weather"
while True:
    city = input("Enter city name: ")
    parameters = {
        "q": city,
        "appid": APIkey,
        "units": "metric"
    }

    response = requests.get(Base_url, params=parameters)
    data = response.json()

    if data.get("cod") != 200:
        print("City not found. Please try again.")
    else:
        city_name = data["name"]
        temp = data["main"]["temp"]
        weather = data["weather"][0]["description"].title()
        humidity = data["main"]["humidity"]

        print("\nWeather Report")
        print(f"City: {city_name}")
        print(f"Temperature: {temp}°C")
        print(f"Weather: {weather}")
        print(f"Humidity: {humidity}%")
        print()
