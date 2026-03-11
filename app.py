from flask import Flask, request, render_template
import extractor

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/upload", methods=["POST"])
def upload():
    file = request.files["file"]
    path = "uploads/" + file.filename
    file.save(path)

    data = extractor.extract_data(path)

    return data

if __name__ == "__main__":
    app.run(debug=True)