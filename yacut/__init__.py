from flask import Flask
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
from settings import Config

MAX_ATTEMPTS_FOR_ID = 1000
MAX_LENGTH_CUSTOM_ID = 16

app = Flask(__name__)
app.config.from_object(Config)
db = SQLAlchemy(app)
migrate = Migrate(app, db)


from . import api_views, error_handlers, views
