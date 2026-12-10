from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv
from model import db, Posts, Comments, Accounts, admin
from flask_admin.contrib.sqla import ModelView
import os

# Create our Flask app object
app = Flask(__name__)

# Configure the flask app instance
CONFIG_TYPE = os.getenv('CONFIG_TYPE', default='config.DevelopmentConfig')
app.config.from_object(CONFIG_TYPE)

# Create an instance of SQLAlchemy as our db object
db.init_app(app)

admin.init_app(app)
admin.add_view(ModelView(Posts, db.session, category="Posts"))
admin.add_view(ModelView(Comments, db.session, category="Comments"))
admin.add_view(ModelView(Accounts, db.session, category="Accounts"))




@app.route('/')
def index():
    return render_template('index.html')


@app.route('/posts/add', methods=['GET', 'POST'])
def add_post():
    if request.method == 'POST':
        new_post = Posts(
            PostTitle=request.form['posttitle'],
            PostContent=request.form['postcontent'],
        )
        db.session.add(new_post)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('add_post.html')


@app.route('/comment/add', methods=['GET', 'POST'])
def add_comment():
    posts = Posts.query.all()  # Students see querying with relationships
    if request.method == 'POST':
        new_comment = Comments(
            CommenterName=request.form['commentername'],
            CommentContent=request.form['commentcontent'],
            #BandID=request.form['bandid']
        )
        db.session.add(new_comment)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('add_comment.html', posts=posts)

@app.route('/account/create', methods=['GET', 'POST'])
def create_account():
    if request.method == 'POST':
        new_account = Accounts(
            AccountName=request.form['accountname'],
            AccountPassword=request.form['accountpassword'],
        )
        db.session.add(new_account)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('add_account.html')

@app.route('/account/login', methods=['GET', 'POST'])
def account_login():
    if request.method == 'POST':
        new_account = Accounts(
            AccountName=request.form['accountname'],
            AccountPassword=request.form['accountpassword'],
        )
        db.session.add(new_account)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('account_login.html')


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


# # Create DB and tables if they don't exist
# with app.app_context():
#     db.create_all()

# # Run the app if this file is launched via Python (instead of flask run --debug)
# if __name__ == '__main__':
#     app.run(debug=True)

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

# @app.route('/members/view')
# def view_by_member():
#     members = Members.query.all()
#     memberships = Memberships.query.all()
#     return render_template('display_by_member.html', members=members,
#     memberships=memberships)

# @app.route('/members/view/<int:id>')
# def view_member(id):
#     member = Members.query.get_or_404(id)
#     memberships = Memberships.query.all()
#     return render_template('view_member.html', member=member, memberships=memberships)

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