from helpers.application import app
from helpers.database import init_db
from helpers.api import api

init_db(app)
api.init_app(app)

if __name__ == "__main__":
    app.run(debug=True, port=5000)