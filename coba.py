from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Pertanyaan inti
questions = [
    ("Apakah Anda batuk lebih dari 2 minggu?", 3),
    ("Apakah Anda mengalami batuk berdarah?", 3),
    ("Apakah Anda mengalami demam lebih dari 1 minggu?", 2),
    ("Apakah Anda sering berkeringat pada malam hari?", 2),
    ("Apakah berat badan Anda turun tanpa sebab?", 2),
    ("Apakah Anda merasa mudah lelah atau lemas?", 1),
]

# Kata kunci analisis cerita
keywords = {
    "batuk darah": 3,
    "batuk berdarah": 3,
    "batuk lama": 2,
    "demam": 2,
    "keringat malam": 2,
    "berat badan turun": 2,
    "sesak": 1,
    "lemas": 1,
    "capek": 1,
}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/get_question", methods=["POST"])
def get_question():
    data = request.json
    index = data.get("index", 0)
    score = data.get("score", 0)

    # Kalau masih ada pertanyaan inti
    if index < len(questions):
        q, val = questions[index]
        return jsonify({
            "type": "question",
            "question": q,
            "value": val
        })

    # Kalau pertanyaan inti sudah habis → minta cerita bebas
    return jsonify({
        "type": "story",
        "message": "Sekarang ceritakan gejala Anda secara bebas."
    })


@app.route("/analyze_story", methods=["POST"])
def analyze_story():
    data = request.json
    story = data.get("story", "").lower()
    score = data.get("score", 0)

    # Analisis kata kunci
    detected = []
    for k, v in keywords.items():
        if k in story:
            score += v
            detected.append({"keyword": k, "value": v})

    # Hasil diagnosis
    if score <= 3:
        level = "Kemungkinan TBC Rendah"
        saran = "Pantau gejala Anda dan jaga kesehatan."
    elif score <= 8:
        level = "Kemungkinan TBC Sedang"
        saran = "Disarankan memeriksakan diri ke puskesmas."
    else:
        level = "Kemungkinan TBC Tinggi"
        saran = "Segera lakukan pemeriksaan dahak atau rontgen."

    return jsonify({
        "detected": detected,
        "level": level,
        "saran": saran
    })


if __name__ == "__main__":
    app.run(debug=True)
