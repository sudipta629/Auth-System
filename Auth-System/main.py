from flask import Flask

from authservish.config import Config
from authservish.models import db
from authservish.routes import auth

app = Flask(__name__)

app.config.from_object(Config)

db.init_app(app)

app.register_blueprint(auth)

with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)