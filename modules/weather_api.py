import requests, os, dotenv

path = os.path.abspath(os.path.join(__file__, "..", "..", ".env"))
KEY = dotenv.get_key(path, "KEY")

def get_weather(city_name, forecast = False):
    format = "weather"
    if forecast == True:
        format = "forecast"
    response = requests.get(f"https://api.openweathermap.org/data/2.5/{format}?q={city_name}&appid={KEY}&lang=ua&units=metric")
    if response.status_code == 200:
        data = response.json()
        return data
    
