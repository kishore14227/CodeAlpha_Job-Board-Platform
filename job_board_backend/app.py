from flask import Flask
from routes import register_routes
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

# register routes
register_routes(app)


@app.route('/')
def home():
    return {"message":"Job Board Backend Running"}


if __name__ == "__main__":
    app.run(debug=True)