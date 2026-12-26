from flask import request, render_template, url_for, flash, redirect, request
from flaskblog import app, db, bcrypt
from flaskblog.forms import RegistrationForm, LoginForm
from flaskblog.models import User, Post
from flask_login import login_user, current_user, logout_user, login_required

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
when the user is logged in, We are still able to click onto the register and login button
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
        user = User.query.filter_by(email=form.email.data).first()      # Will return the first matching record from the database
        if user and bcrypt.check_password_hash(user.password, form.password.data):
            login_user(user, remember=form.remember.data)
            next_page = request.args.get('next') #Get the next page from the request args
            return redirect(next_page) if next_page else redirect(url_for('home'))  # "if next_page is not None, redirect to next_page, else redirect to home"
        else:
            flash('Login Unsuccessful. Please check the username and password', 'danger')
    return render_template('login.html', title='Login', form=form)

@app.route("/logout")
def logout():
    logout_user()
    return redirect(url_for('home'))

# A route that displays the current user accounts name

@app.route("/account")
@login_required
def account():
    return render_template('account.html', title='Account')