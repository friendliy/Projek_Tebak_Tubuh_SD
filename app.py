from flask import Flask, render_template

app = Flask(__name__)

# Data soal (pakai emoji biar simpel & menarik untuk anak SD)
BODY_PARTS = [
    {"id": "mata", "label": "Mata", "emoji": "👁️"},
    {"id": "hidung", "label": "Hidung", "emoji": "👃"},
    {"id": "telinga", "label": "Telinga", "emoji": "👂"},
    {"id": "mulut", "label": "Mulut", "emoji": "👄"},
    {"id": "lidah", "label": "Lidah", "emoji": "👅"},
    {"id": "gigi", "label": "Gigi", "emoji": "🦷"},
    {"id": "tangan", "label": "Tangan", "emoji": "✋"},
    {"id": "kaki", "label": "Kaki", "emoji": "🦶"},
    {"id": "kepala", "label": "Kepala", "emoji": "🧑‍🦱"},
    {"id": "rambut", "label": "Rambut", "emoji": "💇"},
]

@app.route("/")
def index():
    return render_template("index.html", body_parts=BODY_PARTS)

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
