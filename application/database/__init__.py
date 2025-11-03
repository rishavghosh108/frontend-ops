from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from application import app

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///webapp.db'

db = SQLAlchemy(app)
migrate = Migrate(app, db)
