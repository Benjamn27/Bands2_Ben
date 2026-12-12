from flask_sqlalchemy import SQLAlchemy
from flask_admin import Admin
from flask_login import UserMixin


db = SQLAlchemy()

admin = Admin()


class Posts(db.Model):
    PostID = db.Column(db.Integer, primary_key=True)
    PostTitle = db.Column(db.String(80), nullable=False)
    PostContent = db.Column(db.String(80), nullable=False)
    comments = db.relationship('Comments', backref='post', lazy=True)
    #AccountName = db.relationship(db.Integer, db.ForeignKey('Accounts.AccountID'))

class Comments(db.Model):
    CommentID = db.Column(db.Integer, primary_key=True)
    PostID = db.Column(db.Integer, db.ForeignKey('posts.PostID'), nullable=False)
    # CommenterName = db.Column(db.String(80), nullable=False)
    CommentContent = db.Column(db.String(80))

class Users(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    UserName = db.Column(db.String(20), nullable=False, unique=True)
    UserPassword = db.Column(db.String(80), nullable=False)

