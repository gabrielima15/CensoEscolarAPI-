from helpers.application import app
from helpers.api import api

api.init_app(app)


if __name__ == "__main__":
    app.run(debug=True, port=5000)
