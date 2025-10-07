import requests

def get_weather(city, api_key):
    # OpenWeatherMap API URL
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    # Send request
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()

        # Extract main details
        temp = data['main']['temp']
        humidity = data['main']['humidity']
        description = data['weather'][0]['description']
        city_name = data['name']

        print(f"\nWeather in {city_name}:")
        print(f"Temperature: {temp}°C")
        print(f"Humidity: {humidity}%")
        print(f"Condition: {description.capitalize()}")
    else:
        print("City not found or API error!")

# ========== Main Program ==========
api_key = "YOUR_API_KEY"      
city = input("Enter city name: ")
get_weather(city, api_key)
