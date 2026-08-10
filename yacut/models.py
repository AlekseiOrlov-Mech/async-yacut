from datetime import datetime

from . import db


class URLMap(db.Model):
    id = db.Column(db.Integer,
                   primary_key=True)
    original = db.Column(db.String(128),
                         nullable=False)
    short = db.Column(db.String(128),
                      unique=True,
                      nullable=False)
    timestamp = db.Column(db.DateTime,
                          index=True,
                          default=datetime.utcnow)


class Files(db.Model):
    id = db.Column(db.Integer,
                   primary_key=True)
    filename = db.Column(db.String(128),
                         nullable=False)
    link = db.Column(db.String(128),
                     unique=True,
                     nullable=False)
