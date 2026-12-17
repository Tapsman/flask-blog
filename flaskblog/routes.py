from flask import request, render_template, url_for, flash, redirect
from flaskblog import app, db, bcrypt
from flaskblog.forms import RegistrationForm, LoginForm
from flaskblog.models import User, Post
from flask_login import login_user, current_user, logout_user

posts = [
    {
        'author': 'Test user 1',
        'title': 'Post 1',
        'content': 'first content post',
        'date_posted': 'November 20, 2026'
    },

    {
        'author': 'Test user 2',
        'title': 'post 2',
        'content': 'second content post',
        'date_posted': 'December 02, 2026'
    }

]

# Define the route for the application
@app.route("/")
@app.route("/home")
def home():
    return render_template('home.html', posts=posts)

@app.route("/about")
def about():
    return render_template('about.html', title='About')  # Check if it does have title, if not come to else block in jinja machine

#Registration route
"""
But now we would have a problem
when the user gets logged in, We are still able to click onto the register and login button
Which takes us to either the login or the register page
"""
@app.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('home'))
    form = RegistrationForm()
    if form.validate_on_submit():
        hashed_password = bcrypt.generate_password_hash(form.password.data).decode('utf-8')
        user = User(username=form.username.data, email=form.email.data, password=hashed_password)
        db.session.add(user)
        db.session.commit()
        flash('Your account has been created!, you are now able to log in', 'success')
        return redirect(url_for('login')) 
    return render_template('register.html', title='Register', form=form)


#Login route
@app.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('home'))
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first
        if user and bcrypt.check_password_hash(user.password, form.password.data):
            return redirect(url_for('home'))
        else:
            flash('Login Unsuccessful. Please check the username and password', 'danger')
    return render_template('login.html', title='Login', form=form)

@app.route("/logout")
def logout():
    return(url_for('home'))