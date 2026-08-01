from flask import Flask, request, send_file, abort

app = Flask(__name__)

@app.route("/")
def index():
    return """
    <h1>Photos</h1>

    <a href="/image?filename=/var/www/images/1.jpg">
        <img src="/image?filename=/var/www/images/1.jpg" width="250">
    </a>

    <br><br>

    <a href="/image?filename=/var/www/images/2.jpg">
        <img src="/image?filename=/var/www/images/2.jpg" width="250">
    </a>
    """

@app.route("/image")
def image():

    # User-controlled filename
    filename = request.args.get("filename")

    # Validate that the path starts with the expected directory
    if not filename.startswith("/var/www/images/"):
        abort(403)

    return send_file(filename)

if __name__ == "__main__":
    app.run(debug=True)