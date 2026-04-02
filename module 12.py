# import requests
#
# def get_chuck_norris_joke():
#     url = "https://api.chucknorris.io/jokes/random"
#     response = requests.get(url)
#
#     if response.status_code == 200:
#         data = response.json()
#         print(data["value"])  # Only print the joke text
#     else:
#         print("Failed to fetch joke.")
#
# # Main program
# get_chuck_norris_joke()

# question 2
import requests

def get_weather():
    api_key = "1ec5eb983a88b11fb1cc9d847245442f"

    city = input("Enter municipality (city name): ")

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    try:
        response = requests.get(url)
        data = response.json()

        # 👇 این خط خیلی مهمه
        if response.status_code != 200:
            print("API Error:", data.get("message"))
            return

        description = data["weather"][0]["description"]
        temperature = data["main"]["temp"]

        print(f"Weather: {description}")
        print(f"Temperature: {temperature:.2f} °C")

    except requests.exceptions.RequestException:
        print("Error: Network problem occurred.")
    except KeyError:
        print("Error: Unexpected response format.")

get_weather()