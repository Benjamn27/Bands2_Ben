from flask import Flask, render_template, request, redirect, url_for, render_template_string
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv
from model import db, Posts, Comments, Users, admin
from flask_admin.contrib.sqla import ModelView
import os
from flask_login import UserMixin, login_user, logout_user, login_required, LoginManager, current_user
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import InputRequired, Length, ValidationError
from flask_bcrypt import Bcrypt

# Create our Flask app object
app = Flask(__name__)

# Configure the flask app instance
CONFIG_TYPE = os.getenv('CONFIG_TYPE', default='config.DevelopmentConfig')
app.config.from_object(CONFIG_TYPE)
bcrypt = Bcrypt(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"

@login_manager.user_loader
def load_user(user_id):
    return Users.query.get(int(user_id))

class RegistrationForm(FlaskForm):
    username = StringField(validators=[InputRequired(), Length(min=4, max=20)], render_kw={"placeholder": "Username"})
    password = PasswordField(validators=[InputRequired(), Length(min=4, max=20)], render_kw={"placeholder": "Password"})
    submit = SubmitField("Register")

    def validate_username(self, username):
        existing_user_username = Users.query.filter_by(UserName=username.data).first()
        if existing_user_username:
            raise ValidationError("That username already exists. Please choose a different one.")

class LoginForm(FlaskForm):
    username = StringField(validators=[InputRequired(), Length(min=4, max=20)], render_kw={"placeholder": "Username"})
    password = PasswordField(validators=[InputRequired(), Length(min=4, max=20)], render_kw={"placeholder": "Password"})
    submit = SubmitField("Login")



        
# Create an instance of SQLAlchemy as our db object
db.init_app(app)

admin.init_app(app)
admin.add_view(ModelView(Posts, db.session, category="Posts"))
admin.add_view(ModelView(Comments, db.session, category="Comments"))
admin.add_view(ModelView(Users, db.session, category="Users"))



@app.route('/')
def index():
    return render_template('index.html')


@app.route('/posts/add', methods=['GET', 'POST'])
def add_post():
    if request.method == 'POST':
        postTitle=request.form['posttitle']
        postContent=request.form['postcontent']
        if not postContent or not postTitle:
            error = "An issue prevented your post from posting. Please try again"
            return render_template("add_post.html", error=error)   
        try:
            new_post = Posts(
                PostTitle=postTitle,
                PostContent=postContent,
            )
            db.session.add(new_post)
            db.session.commit()
        except Exception as e:
            db.session.rollback()
            error = "An issue prevented your post from posting. Please try again"
            return render_template("add_post.html", error=error)


        return redirect(url_for('index'))
    return render_template('add_post.html')


@app.route('/comment/add/<int:id>', methods=['GET', 'POST'])
def add_comment(id):
    post = Posts.query.get_or_404(id)
    if request.method == 'POST':
        postid = id
        commentContent = request.form['commentcontent']
        if not commentContent:
            error = "An issue prevented your comment from posting. Please try again"
            return render_template("add_comment.html", error=error)
        try:
            new_comment = Comments(
                PostID = postid,
                CommentContent= commentContent
            )
            db.session.add(new_comment)
            db.session.commit()
        except Exception as e:
            error = "An issue prevented your comment from posting. Please try again"
            return render_template("add_comment.html", error=error)
        
        return redirect(url_for('index'))
    return render_template('add_comment.html', post=post)

# @app.route('/account/create', methods=['GET', 'POST'])
# def create_account():
#     if request.method == 'POST':
#         new_account = Accounts(
#             AccountName=request.form['accountname'],
#             AccountPassword=request.form['accountpassword'],
#         )
#         db.session.add(new_account)
#         db.session.commit()
#         return redirect(url_for('index'))
#     return render_template('add_account.html')

# @app.route('/account/login', methods=['GET', 'POST'])
# def account_login():
#     if request.method == 'POST':
#         new_account = Accounts(
#             AccountName=request.form['accountname'],
#             AccountPassword=request.form['accountpassword'],
#         )
#         db.session.add(new_account)
#         db.session.commit()
#         return redirect(url_for('index'))
#     return render_template('account_login.html')

@app.route('/posts/view')
def view_all_posts():
    posts = Posts.query.all()
    return render_template('view_all_posts.html', posts=posts)

@app.route('/posts/view/<int:id>')
def view_post(id):
    post = Posts.query.get_or_404(id)
    return render_template('view_post.html', post=post)

@app.route('/account/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = Users.query.filter_by(UserName=form.username.data).first()
        if user and bcrypt.check_password_hash(user.UserPassword, form.password.data):
            login_user(user)
            return redirect(url_for('dashboard'))
        else:
            error = "Invalid username or password. Please try again."
            return render_template('account_login.html', form=form, error=error)
    return render_template('account_login.html', form=form)

@app.route('/account/logout', methods=['GET', 'POST'])
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))

@app.route('/account/register', methods=['GET', 'POST'])
def register():
    form = RegistrationForm()
    if form.validate_on_submit():
        hashed_password = bcrypt.generate_password_hash(form.password.data)
        new_user = Users(UserName=form.username.data, UserPassword=hashed_password)
        db.session.add(new_user)
        db.session.commit()
        return redirect(url_for('login'))
    return render_template('add_account.html', form=form)

@app.route('/account/dashboard', methods=['GET', 'POST'])
@login_required
def dashboard():
    return render_template('account_dashboard.html')
# @app.route('/albums/add', methods=['GET', 'POST'])
# def add_album():
#     bands = Bands.query.all()
#     if request.method == 'POST':
#         new_album = Albums(
#             AlbumTitle=request.form['albumtitle'],
#             ReleaseYear=request.form['releaseyear'],
#         )
#         db.session.add(new_album)
#         db.session.commit()
#         return redirect(url_for('index'))
#     return render_template('add_album.html', bands=bands)


# @app.route('/memberships/add', methods=['GET','POST'])
# def add_membership():
#     bands = Bands.query.all()
#     members = Members.query.all()
#     if request.method == 'POST':
#         try:
#             membership = Memberships(
#             BandID=request.form.get('bandid'),
#             MemberID=request.form.get('memberid'),
#             Role=request.form.get('role'),
#             StartYear=request.form.get('startyear') or None,
#             EndYear=request.form.get('endyear') or None
#             )
#             db.session.add(membership)
#             db.session.commit()
#             # flash('Membership assigned', 'success')
#             return redirect(url_for('view_by_band'))
#         except Exception as e:
#             db.session.rollback()
#             error = f"Error adding new membership: {e}"
#             return render_template('add_membership.html', bands=bands, members=members,
# error=error)
#     return render_template('add_membership.html', bands=bands, members=members)

# @app.route('/band/view')
# def view_by_band():
#     bands = Bands.query.all() 
#     memberships = Memberships.query.all()
#     return render_template('display_by_band.html', bands=bands, memberships=memberships)       

# @app.route('/bands/view/<int:id>')
# def view_band(id):
#     band=Bands.query.get_or_404(id)
#     memberships = Memberships.query.all()
#     return render_template('view_band.html', band=band, memberships=memberships)

# @app.route('/memberships/edit/<int:id>', methods=['GET','POST'])
# def edit_memberships(id):
#     membership = Memberships.query.get_or_404(id)
#     bands = Bands.query.all()
#     members = Members.query.all()
#     if request.method == 'POST':
#         membership.MembershipID = request.form.get('membership_id')
#         membership.BandID = request.form.get('bandid')
#         membership.MemberID = request.form.get('memberid')
#         membership.Role = request.form.get('role')
#         membership.StartYear = request.form.get('startyear') or None
#         membership.EndYear = request.form.get('endyear') or None
#         db.session.commit()
#         # flash('Membership updated', 'success')
#         return redirect(url_for('view_by_band'))
#     return render_template('edit_membership.html', membership=membership, bands=bands, members=members)


# @app.route('/memberships/delete/<int:id>')
# def delete_membership(id):
#     membership = Memberships.query.get_or_404(id)
#     db.session.delete(membership)
#     db.session.commit()
#     # flash('Membership removed', 'success')
#     return redirect(url_for('view_by_band'))

# @app.route('/bands/edit/<int:band_id>')
# def edit_band(band_id):
#     band = Bands.query.get_or_404(band_id)
#     if request.method == 'POST':
#         try:
#             band.Name = request.form.get('bandname')
#             band.FormedYear = request.form.get('formedyear')
#             band.HomeLocation = request.form.get('homelocation')
#             db.session.add(band)
#             db.session.commit()
#             return redirect(url_for('view_by_band'))
#         except Exception as e:
#             db.session.rollback()
#             error = f"Error updating band: {e}"
#             return render_template('edit_band.html', band=band, error=error)
#     return render_template('edit_band.html', band=band)

# @app.route('/bands/delete/<int:band_id>')
# def delete_band(band_id):
#     band = Bands.query.get_or_404(band_id)
#     try:
#         db.session.delete(band)
#         db.session.commit()
#         return redirect(url_for('view_by_band'))
#     except Exception as e:
#         db.session.rollback()
#         error = f"Error deleting band: {e}"
#         return redirect(url_for('view_by_band'))





# @app.route('/ownership/add', methods=['GET','POST'])
# def add_ownership():
#     bands = Bands.query.all()
#     albums = Albums.query.all()
#     if request.method == 'POST':
#         try:
#             ownership = Ownership(
#             BandID=request.form.get('bandid'),
#             AlbumID=request.form.get('albumid'),
#             )
#             db.session.add(ownership)
#             db.session.commit()
#             # flash('Membership assigned', 'success')
#             return redirect(url_for('view_by_band'))
#         except Exception as e:
#             db.session.rollback()
#             error = f"Error adding new ownership: {e}"
#             return render_template('add_ownership.html', bands=bands, albums=albums,
# error=error)
#     return render_template('add_ownership.html', bands=bands, albums=albums)

# @app.route('/albums/view')
# def view_by_album():
#     albums = Albums.query.all()
#     ownerships = Ownership.query.all()
#     return render_template('display_by_album.html', albums=albums,
#     ownerships=ownerships)

# @app.route('/albums/view/<int:id>')
# def view_album(id):
#     album = Albums.query.get_or_404(id)
#     ownership = Ownership.query.all()
#     return render_template('view_album.html', album=album, ownership=ownership)

# @app.route('/ownership/edit/<int:id>', methods=['GET','POST'])
# def edit_ownership(id):
#     ownership = Ownership.query.get_or_404(id)
#     bands = Bands.query.all()
#     albums = Albums.query.all()
#     if request.method == 'POST':
#         ownership.OwnershipID = request.form.get('ownership_id')
#         ownership.BandID = request.form.get('bandid')
#         ownership.AlbumID = request.form.get('albumid')
#         db.session.commit()
#         # flash('Membership updated', 'success')
#         return redirect(url_for('view_by_band'))
#     return render_template('edit_ownership.html', ownership=ownership, bands=bands, albums=albums)


# @app.route('/ownership/delete/<int:id>')
# def delete_ownership(id):
#     ownership = Ownership.query.get_or_404(id)
#     db.session.delete(ownership)
#     db.session.commit()
#     # flash('Membership removed', 'success')
#     return redirect(url_for('view_by_band'))


# Create DB and tables if they don't exist
with app.app_context():
    db.create_all()

# Run the app if this file is launched via Python (instead of flask run --debug)
if __name__ == '__main__':
    app.run(debug=True)