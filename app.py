from flask import Flask, jsonify, request, render_template
import json
import csv
import random

# ✅ STEP 1: CREATE APP FIRST
app = Flask(__name__)

# ✅ STEP 2: ROUTES AFTER THAT

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/data')
def get_data():
    types = ["OSINT", "HUMINT", "IMINT"]
    data = []

    for i in range(50):
        data.append({
            "lat": random.uniform(8, 37),
            "lng": random.uniform(68, 97),
            "type": random.choice(types),
            "info": f"Auto-generated intel {i}"
        })

    return jsonify(data)


@app.route('/upload', methods=['POST'])
def upload():
    file = request.files['file']
    data = []

    if file:
        csv_data = csv.DictReader(file.read().decode('utf-8').splitlines())
        for row in csv_data:
            data.append({
                "lat": float(row['lat']),
                "lng": float(row['lng']),
                "type": row['type'],
                "info": row['info']
            })

    return jsonify(data)


# ✅ STEP 3: RUN APP LAST
if __name__ == '__main__':
    app.run(debug=True)