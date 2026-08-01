from flask import Flask, request, send_file, abort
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
    # Vulnerable: Take the filename from the query parameters
    filename = request.args.get("filename")

    # Vulnerable: Try to prevent directory traversal attacks by checking for "../" in the filename
    if "../" in filename:
        abort(403)

    # Vulnerable: Construct the path to the image file
    image_path = os.path.join("images", filename)

    print(f"Requested : {filename}")
    print(f"Opening   : {image_path}")

    # Vulnerable: Send the image file to the client
    return send_file(image_path)

if __name__ == "__main__":
    app.run(debug=True)