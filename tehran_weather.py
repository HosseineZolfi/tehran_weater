
from http.server import HTTPServer, BaseHTTPRequestHandler
import webbrowser
import threading

HTML = """
<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>آب و هوای تهران</title>

<style>
body {
    font-family: Tahoma, sans-serif;
    background: linear-gradient(135deg,#1565c0,#42a5f5);
    color: white;
    text-align: center;
    padding: 40px 15px;
}
.card {
    max-width: 400px;
    margin: auto;
    padding: 30px;
    background: rgba(0,0,0,0.2);
    border-radius: 20px;
}
.temp {
    font-size: 65px;
    margin: 20px;
}
.info {
    display: flex;
    justify-content: space-around;
    margin: 25px 0;
}
button {
    padding: 12px 25px;
    border: none;
    border-radius: 10px;
    cursor: pointer;
    font-size: 16px;
}
</style>
</head>

<body>
<div class="card">
    <h2>🌤 آب و هوای تهران</h2>
    <div id="status">در حال دریافت اطلاعات...</div>
    <div class="temp" id="temp">--°</div>
    <h3 id="condition">---</h3>

    <div class="info">
        <div>💧 رطوبت<br><b id="humidity">--</b>%</div>
        <div>💨 سرعت باد<br><b id="wind">--</b> km/h</div>
    </div>

    <p>آخرین به‌روزرسانی: <span id="time">--</span></p>
    <button onclick="getWeather()">🔄 به‌روزرسانی</button>
</div>

<script>
async function getWeather() {
    document.getElementById("status").innerText = "در حال دریافت اطلاعات...";

    try {
        const url = "https://api.open-meteo.com/v1/forecast"
          + "?latitude=35.6892&longitude=51.3890"
          + "&current=temperature_2m,relative_humidity_2m,"
          + "apparent_temperature,weather_code,wind_speed_10m"
          + "&timezone=Asia%2FTehran";

        const response = await fetch(url);
        if (!response.ok) throw new Error("خطا در دریافت اطلاعات");

        const data = await response.json();
        const w = data.current;

        const conditions = {
            0: "آفتابی ☀️",
            1: "عمدتاً صاف 🌤",
            2: "نیمه ابری ⛅",
            3: "ابری ☁️",
            45: "مه آلود 🌫",
            48: "مه یخ زده 🌫",
            51: "نم نم باران 🌦",
            53: "باران ملایم 🌧",
            55: "باران شدید 🌧",
            61: "بارندگی 🌧",
            63: "باران متوسط 🌧",
            65: "باران شدید 🌧",
            71: "برف ❄️",
            73: "برف متوسط ❄️",
            75: "برف شدید ❄️",
            80: "رگبار 🌧",
            81: "رگبار متوسط 🌧",
            82: "رگبار شدید 🌧",
            95: "رعد و برق ⛈"
        };

        document.getElementById("temp").innerText =
            Math.round(w.temperature_2m) + "°";

        document.getElementById("condition").innerText =
            conditions[w.weather_code] || "وضعیت نامشخص";

        document.getElementById("humidity").innerText =
            w.relative_humidity_2m;

        document.getElementById("wind").innerText =
            w.wind_speed_10m;

        document.getElementById("time").innerText =
            w.time.replace("T", " ");

        document.getElementById("status").innerText =
            "تهران - ایران";

    } catch (error) {
        document.getElementById("status").innerText =
            "خطا در اتصال به اینترنت یا دریافت اطلاعات!";
    }
}

getWeather();
</script>
</body>
</html>
"""

class WeatherHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(HTML.encode("utf-8"))

    def log_message(self, *args):
        pass

server = HTTPServer(("127.0.0.1", 8000), WeatherHandler)

print("Weather app is running!")
print("Open: http://127.0.0.1:8000")

threading.Timer(
    1, lambda: webbrowser.open("http://127.0.0.1:8000")
).start()

try:
    server.serve_forever()
except KeyboardInterrupt:
    print("Server stopped.")
    server.server_close()

