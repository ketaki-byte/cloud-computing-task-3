from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/api/data")
def get_data():
    return jsonify({
        "cloud": "AWS",
        "service": "Backend API",
        "status": "Connected successfully"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
