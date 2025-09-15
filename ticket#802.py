import re
from flask import request, abort
@app.route("/weather")
def weather():
    city = request.args.get("city", "").strip()
    # Validate city: must be non-empty and contain only alphabets
    if not city or not re.match(r'^[A-Za-z]+$', city):
        return "Error: Invalid city name. Please enter alphabets only.", 400
    return f"Sunny in {city}"

