from flask import Flask, request, send_file, abort
import os

app = Flask(__name__)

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

    filename = request.args.get("filename")

    # Validate file extension
    if not filename.endswith(".jpg"):
        abort(403)

    image_path = os.path.join("images", filename)

    return send_file(image_path)

if __name__ == "__main__":
    app.run(debug=True)