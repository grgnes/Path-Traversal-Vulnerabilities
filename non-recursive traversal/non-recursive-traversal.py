from flask import Flask, request, send_file
import os

app = Flask(__name__)

@app.route("/")
def index():
    return """
    <h1>Photos</h1>

    <a href="/image?filename=1.jpg">
        <img src="/image?filename=1.jpg" width="250">
    </a>

    <br><br>

    <a href="/image?filename=2.jpg">
        <img src="/image?filename=2.jpg" width="250">
    </a>
    """

@app.route("/image")
def image():

    # User-controlled filename
    filename = request.args.get("filename")

    print("Original :", filename)

    # Remove traversal sequences only once (Vulnerable)
    filename = filename.replace("../", "")

    print("Filtered :", filename)

    BASE_DIR = os.path.abspath("images")

    image_path = os.path.abspath(
        os.path.join(BASE_DIR, filename)
    )

    print("Final :", image_path)

    return send_file(image_path)

if __name__ == "__main__":
    app.run(debug=True)