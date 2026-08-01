from flask import Flask, request, send_file, abort
import os

app = Flask(__name__)

BASE_DIR = os.path.abspath("images")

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

    filename = request.args.get("filename")

    # contruct the absolute path to the image file
    image_path = os.path.abspath(
        os.path.join(BASE_DIR, filename)
    )

    print(f"Requested : {filename}")
    print(f"Resolved  : {image_path}")

    # Prevent path traversal by validating that the resolved path is inside the allowed directory.
    if not image_path.startswith(BASE_DIR):
        abort(403)

    return send_file(image_path)

if __name__ == "__main__":
    app.run(debug=True)