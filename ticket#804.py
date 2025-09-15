from flask import Flask, request, escape
import re
app = Flask(__name__)
@app.route("/weather")
def weather():
    city = request.args.get("city", "")
    # Validate city name: only letters and spaces allowed
    if not re.match(r'^[a-zA-Z\s]+$', city):
        return "Invalid city name", 400
    # Escape city to prevent injection
    safe_city = escape(city)
    return f"Sunny in {safe_city}"

