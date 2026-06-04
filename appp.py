from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Maze Agent</h1>
    <p>Agent is running successfully!</p>
    """

app.run(host="0.0.0.0", port=5000)