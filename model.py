from flask_sqlalchemy import SQLAlchemy
from flask_admin import Admin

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
    

class Accounts(db.Model):
    AccountID = db.Column(db.Integer, primary_key=True)
    AccountName = db.Column(db.String(80), nullable=False)
    AccountPassword = db.Column(db.String(80), nullable=False)

