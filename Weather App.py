import requests

api_key = "your_api_key" #replace with your real API key
city = input("Enter your city: ")

response = requests.get(f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}")

weather_data = response.json()

if response.status_code == 200:
    description = weather_data["weather"][0]["description"]
    temperature = weather_data["main"]["temp"]
    print(f"weather in {city}:{description}")
    print(f"Temprature: {temperature}°C")
else:
    print("City not found or API error.")    

