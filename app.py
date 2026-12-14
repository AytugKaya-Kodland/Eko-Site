import os

from dotenv import load_dotenv
from flask import Flask, flash, jsonify, redirect, render_template, request, url_for
from google import genai
from google.genai import types

load_dotenv()

app = Flask(__name__)
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "eko-hesaplayici-demo-anahtari")

# GEMINI_API_KEY'i .env dosyasından okur
ai_client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
AI_MODEL = "gemini-3.5-flash-lite"

FACTORS = {"electricity": 0.42, "gas": 2.0, "car": 0.192, "flight": 0.255}

AI_SYSTEM = """Sen Eko'nun karbon ayak izi asistanısın. Kullanıcı nerelere,
ne sıklıkla ve hangi araçla gittiğini yazar. Türkçe yanıtla.
Tahmini mesafeyi, yakıt tüketimini (litre) ve CO2 miktarını (kg) hesapla,
varsayımlarını açıkça belirt. En fazla 120 kelime yaz ve sonda tek bir
pratik tasarruf önerisi ver. Konu dışı sorulara cevap ver ama sadece konunun çok dışındaysa veya uygunsuz bir şey söylerse veya uygunsuz şekilde söylerse."""


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    values = {"electricity": "250", "gas": "80", "car": "600", "flight": "1"}
    if request.method == "POST":
        try:
            values = {key: request.form.get(key, "0") for key in FACTORS}
            amounts = {key: max(0, float(value or 0)) for key, value in values.items()}
            emissions = {key: amounts[key] * FACTORS[key] for key in FACTORS}
            total = sum(emissions.values())
            result = {
                "total": round(total, 1),
                "per_day": round(total / 30, 1),
                "breakdown": emissions,
                "trees": round(total / 21.8, 1),
            }
        except ValueError:
            flash("Lütfen Tüm Kutucuklara Bir Sayı Girin.", "error")
            return redirect(url_for("index"))
    return render_template("index.html", result=result, values=values)


@app.route("/api/eko-ai", methods=["POST"])
def eko_ai():
    data = request.get_json(silent=True) or {}
    mesaj = (data.get("mesaj") or "").strip()
    if not mesaj or len(mesaj) > 600:
        return jsonify(hata="Mesaj boş ya da çok uzun."), 400
    try:
        response = ai_client.models.generate_content(
            model=AI_MODEL,
            contents=mesaj,
            config=types.GenerateContentConfig(
                system_instruction=AI_SYSTEM,
                max_output_tokens=800,
            ),
        )
        return jsonify(cevap=response.text)
    except Exception:
        app.logger.exception("Eko AI hatası")
        return jsonify(hata="AI şu an yanıt veremiyor, biraz sonra tekrar dene."), 500


@app.route("/rehber")
def guide():
    return render_template("guide.html")


@app.route("/hakkinda")
def about():
    return render_template("about.html")


@app.errorhandler(404)
def not_found(_error):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True)