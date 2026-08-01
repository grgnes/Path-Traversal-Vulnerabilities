from flask import Flask, request, send_file, abort
import os

app = Flask(__name__)

BASE_DIR = os.path.abspath("images")

@app.route("/")
def index():
    return """
    <h1>Photos</h1>

    <a href="/images?filename=1.jpg">
        <img src="/images?filename=1.jpg" width="250">
    </a>

    <br><br>

    <a href="/images?filename=2.jpg">
        <img src="/images?filename=2.jpg" width="250">
    </a>
    """

@app.route("/images")
def image():

    # User-controlled filename
    filename = request.args.get("filename")

    # Resolve the requested file to its absolute path
    image_path = os.path.abspath(
        os.path.join(BASE_DIR, filename)
    )

    # Ensure the file stays inside the images directory
    if not image_path.startswith(BASE_DIR + os.sep):
        abort(403)

    # Validate the file extension
    if not image_path.lower().endswith(".jpg"):
        abort(403)

    return send_file(image_path)

if __name__ == "__main__":
    app.run(debug=True)