from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

PRODOTTI = [
    {"id": 1, "nome": "Mouse", "prezzo": 19.90, "prezzo_ivato": 24.28},
    {"id": 2, "nome": "Tastiera", "prezzo": 45.00, "prezzo_ivato": 54.90},
    {"id": 3, "nome": "Monitor 24 pollici", "prezzo": 149.00, "prezzo_ivato": 181.78},
    {"id": 4, "nome": "Cuffie", "prezzo": 39.50, "prezzo_ivato": 48.19},
]

@app.route("/api/prodotti")
def get_prodotti():
    return jsonify(PRODOTTI)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)