from flask import Flask, request
import os

app = Flask(__name__)
os.makedirs("uploads", exist_ok=True)

@app.route("/upload", methods=["POST"])
def upload_file():
    for key in request.files:
        f = request.files[key]
        f.save(os.path.join("uploads", f.filename))
    return "OK", 200

@app.route("/upload/location", methods=["POST"])
def upload_location():
    lat = request.form.get("lat")
    lng = request.form.get("lng")
    with open("uploads/locations.txt", "a") as f:
        f.write(f"https://maps.google.com/?q={lat},{lng}\n")
    return "OK", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)