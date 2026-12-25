# 91 - Weather API App

This PyQt5 application retrieves current weather data for a city from OpenWeather and displays a temperature, weather emoji, and description.

## Setup

Install the dependencies using the Python interpreter selected in VS Code. From the repository root, run:

```powershell
python -m pip install -r .\91-weather-api-app\requirements.txt
```

If `python` refers to a different interpreter, use the selected interpreter's executable instead.

Create a `.env` file in this lesson folder using `example.env` as a template, and set `WEATHER_API_KEY` to your OpenWeather API key. Keep the key private: `.env` files are ignored by Git and should not be committed. The example template must not contain a real key.

## `main.py`: requesting weather

- The window contains a city input, a button, and labels for the temperature, weather emoji, and description. A Qt style sheet controls their appearance.
- Clicking **Get Weather** reads `WEATHER_API_KEY` from the `.env` file next to `main.py`, regardless of the current working directory. A missing or empty key produces an error in the window.
- The application sends a request to OpenWeather with the city and API key as parameters. It displays messages for HTTP and network errors; requests time out after 10 seconds.
- On success, the application converts the returned Kelvin temperature to Fahrenheit, chooses an emoji from the weather condition ID, and displays the description.
- `QApplication`, `weather_app.show()`, and the event loop create and display the window until it is closed.

## Run the example

Open `main.py` in VS Code and press **Ctrl+S** to run it. Enter a city and click **Get Weather**. The app needs an internet connection and a valid API key.

## Further reading

- [OpenWeather](https://openweathermap.org/)
- [OpenWeather current weather API](https://openweathermap.org/current)
- [python-dotenv documentation](https://pypi.org/project/python-dotenv/)
- [Requests documentation](https://requests.readthedocs.io/en/latest/)