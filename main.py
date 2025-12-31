from flask import Flask, request, jsonify
import re

app = Flask(__name__)

def extract_date_from_filename(filename):
    match = re.match(r"(\d{2}) (\d{2}) (\d{4})_\d+\.pdf", filename)
    if match:
        day, month, year = match.groups()
        return f"{day}/{month}/{year}"
    return None

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_json()
    filename = data.get("filename")

    if not filename:
        return jsonify({"error": "filename manquant"}), 400

    extracted_date = extract_date_from_filename(filename)

    if extracted_date:
        return jsonify({
            "date_prononcee": extracted_date,
            "filename": filename
        }), 200
    else:
        return jsonify({
            "error": "Format de nom de fichier non reconnu",
            "filename": filename
        }), 400

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
