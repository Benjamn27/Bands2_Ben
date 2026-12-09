from flask_sqlalchemy import SQLAlchemy
from flask_admin import Admin

db = SQLAlchemy()

admin = Admin()


class Posts(db.Model):
    PostID = db.Column(db.Integer, primary_key=True)
    PostTitle = db.Column(db.String(80), nullable=False)
    PostContent = db.Column(db.String(80), nullable=False)
    AccountID = db.relationship(db.Integer, db.ForeignKey('Accounts.AccountID'), nullable=False)

class Comments(db.Model):
    CommentID = db.Column(db.Integer, primary_key=True)
    CommenterName = db.Column(db.String(80), nullable=False)
    CommentContent = db.Column(db.String(80))
    PostID = db.relationship(db.Integer, db.ForeignKey('Posts.PostID'), nullable=False)

class Accounts(db.Model):
    AccountID = db.Column(db.Integer, primary_key=True)
    AccountName = db.Column(db.String(80), nullable=False)
    AccountPassword = db.Column(db.String(80), nullable=False)

