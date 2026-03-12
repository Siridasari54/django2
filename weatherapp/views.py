from django.shortcuts import render
import requests

def home(request):
    data = {}
    error = None

    if request.method == "POST":
        city = request.POST.get('city')

        api_key = "d0eb238c19a35906f445318ecce02d56"  # Your API Key
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

        try:
            response = requests.get(url)
            weather = response.json()

            if weather.get("cod") != 200:
                error = "City not found. Please enter a valid city name."
            else:
                data = {
                    "city": weather["name"],
                    "temp": weather["main"]["temp"],
                    "humidity": weather["main"]["humidity"],
                    "wind": weather["wind"]["speed"],
                    "desc": weather["weather"][0]["description"]
                }
        except requests.exceptions.RequestException:
            error = "Unable to get weather data. Please try again later."

    return render(request, "weatherapp/weather.html", {"data": data, "error": error})