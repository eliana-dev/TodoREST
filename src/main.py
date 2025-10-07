from flask import Flask
from blueprints import task

app = Flask(__name__)
app.register_blueprint(task.bp)


@app.route("/alive")
def health_check():
    return "TODOREST API is Alive!"


if __name__ == "__main__":
    app.run(debug=True)
