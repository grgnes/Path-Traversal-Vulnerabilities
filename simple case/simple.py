from flask import Flask, request, send_file
import os

app = Flask(__name__)

@app.route("/") 
def index():
    return """
    <h1>Photos</h1>

    <a href="/image?filename=1.jpg">  // link to the first image
        <img src="/image?filename=1.jpg" width="250"> // display the first image
    </a> 

    <br><br>

    <a href="/image?filename=2.jpg">
        <img src="/image?filename=2.jpg" width="250">
    </a>
    """

@app.route("/image")
def image():

    # Vulnerable: get the filename from the query parameters
    filename = request.args.get("filename") 

    # Vulnerable: its not checking if the file exists or not
    image_path = os.path.join("images", filename) 

    print(f"Requested: {filename}")
    print(f"Opening  : {image_path}")

    # Vulnerable: it can read outside the images folder
    return send_file(image_path) 

if __name__ == "__main__":
    app.run(debug=True)