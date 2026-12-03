from flask import Flask, jsonify, request
import requests

app = Flask(__name__)

# Replace with your actual OpenWeatherMap API key
API_KEY = "YOUR_OPENWEATHERMAP_API_KEY"


@app.route("/weather", methods=["GET"])
def get_weather():
    city = request.args.get("city", "London")
    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}&appid={API_KEY}&units=metric"
    )

    response = requests.get(url)

    if response.status_code != 200:
        return jsonify({"error": "City not found or API error"}), 404

    data = response.json()

    formatted = {
        "city": data["name"],
        "temperature": data["main"]["temp"],
        "feels_like": data["main"]["feels_like"],
        "humidity": data["main"]["humidity"],
        "description": data["weather"][0]["description"],
        "wind_speed": data["wind"]["speed"],
    }

    return jsonify(formatted)


if __name__ == "__main__":
    app.run(debug=True)