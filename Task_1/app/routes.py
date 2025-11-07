from flask import Blueprint, render_template, request, redirect, url_for, flash

from Task_1.app.forms import RegisterForm

import bleach, logging
from datetime import datetime

main = Blueprint('main', __name__)

#Set up for logging systems (format and datetime)
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',)

#List of safe tags
safe_tags = ["b", "i", "u", "em", "strong", "a", "p", "ul", "ol", "li"]
safe_attrs = {"a" : ["href", "title"]}

@main.route('/', methods=['GET'])
def home():
    return redirect(url_for('main.register'))

@main.route('/register', methods=['GET', 'POST'])
def register():
    #Defining variables passed between python and html webpage
    form = RegisterForm()
    username = email = bio = None

    #When form is submit
    if form.validate_on_submit():
        username = form.username.data.strip()
        email = form.email.data.strip()
        bio = form.bio.data or ""

        #Takes bio and checks against input tags and attributes, then removes not allowed tags and returns string back
        cleaned_bio = bleach.clean(bio, tags=safe_tags, attrs=safe_attrs, strip=True)

        #Stores IP and current time
        ip = request.remote_addr or "uknown"
        now = datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")

        #If bios don't match, most likely an unauthorised tag so log as a warning
        if cleaned_bio != bio:
            logging.warning(f"[{now}]IP {ip} - Bio contained unauthorised tag(s). Username: {username}")

        #Else, successful registration (log info)
        logging.info(f"[{now}]IP {ip} - Registration successful for Username: {username}")

        flash("Registration Successful", "success")

    elif request.method == 'POST':
        ip = request.remote_addr or "uknown"
        now = datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")
        logging.warning(f"[{now}]IP {ip} - Failed validation Error: {form.errors}")

    return render_template('register.html', form=form, username=username, email=email, bio=bio)