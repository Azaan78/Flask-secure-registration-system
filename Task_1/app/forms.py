from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, TextAreaField
from wtforms.validators import DataRequired, Email, EqualTo, Length, Regexp, Optional, ValidationError
import re, string

#Defines reserved names, email endings and common passswords
ReservedNames = {"admin", "root", "superuser"}
AllowedEmails = {".edu", ".ac.uk", ".org"}
CommonPasswords = {"password123", "admin", "123456", "qwerty", "letmein",
                   "welcome", "iloveyou", "abc123", "monkey", "football"}

#Used to ensure only characters and underscores are used (no spaces ot numbers or special characters)
_username_re = re.compile(r'^[A-Za-z_]+$')

#Defining class for registration form
class RegisterForm(FlaskForm):

    #Defining username field in form, field is mandatory, length 3-30 and can only be characters or underscores
    username = StringField('Username', validators=[
        DataRequired(message='Username required'),
        Length(min=3, max=30, message='Username must be between 3 and 30 characters long.'),
        Regexp(_username_re, message='Username must only contain letters and underscores.')
    ])

    #Defining email field in form, field is mandatory and an email
    email = StringField('Email', validators=[
        DataRequired(message='Email required'),
        Email(message='Email a valid email')
    ])

    #Defining password field in form, field is mandatory and at least 12 characters long
    password = PasswordField('Password', validators=[
        DataRequired(message='Password required'),
        Length(min=12, message='Password must be at least 12 characters long.')
    ])

    #Defining password confirm field in form, field is mandatory and must be same as password
    confirm = PasswordField('Confirm Password', validators=[
        DataRequired(message='Confirm password required'),
        EqualTo('password', message='Passwords must match.')
    ])

    bio = TextAreaField('Bio (optional)', validators=[Optional()])

    #Defining submit button in form
    submit = SubmitField('Register')

    def validate_username(self, field):
        #Takes username field, if no data is held then it is stored as ""
        input = (field.data or "").strip()
        #Raises an error if username empty
        if not input:
            raise ValidationError('Username cannot be empty.')
        #Raises an error if length wrong
        if len(input) < 3 or len(input) > 30:
            raise ValidationError('Username must be between 3 and 30 characters long.')
        #Raises an error if characters aren't letters or underscores
        if not _username_re.match(input):
            raise ValidationError('Username must only contain letters and underscores.')
        #Converts input to lowercase as all reserved names are, then checks in list
        if input.lower() in ReservedNames:
            raise ValidationError('Username reserved. Try a different username.')

    def validate_email(self, field):
        #Takes email field, if no data is held then it is stored as ""
        input = (field.data or "").strip().lower()
        #Raises an error if email empty
        if not input:
            raise ValidationError('Email cannot be empty.')
        #Checks suffix is in allowed email list
        if not any(input.endswith(suf) for suf in AllowedEmails):
            raise ValidationError('Email must end with an extension such as .edu, .ac.uk or .org')

    def validate_password(self, field):
        input = (field.data or "").strip()
        #Checks to make sure length of password is at least 12
        if len(input) < 12:
            raise ValidationError('Password must be at least 12 characters long.')
        #Uses RegEx to check if there is at least one uppercase letter
        if not re.search(r'[A-Z]',input):
            raise ValidationError('Password must contain at least one capital letter.')
        #Uses RegEx to check if there is at least one lowercase letter
        if not re.search(r'[a-z]',input):
            raise ValidationError('Password must contain at least one lower case letter.')
        #Uses RegEx to check if there is at least one number digit
        if not re.search(r'[0-9]',input):
            raise ValidationError('Password must contain at least one digit.')
        #uses string manipulation to check if there is at least one special character
        if not any(char in string.punctuation for char in input):
            raise ValidationError('Password must contain at least one special character.')
        #Uses RegEx to check if there is no whitespaces
        if re.search(r'\s+',input):
            raise ValidationError('Password cannot contain spaces.')

        #Stores username and email below
        username = (self.username.data or '').strip()
        email = (self.email.data or '').strip()

        #Converts username to lowercase and checks to see if it is inside the password
        if username.lower() in input.lower():
            raise ValidationError('Password must not contain usernames.')

        #Converts email to lowercase and checks to see if it is inside the password
        firstHalf = email.split('@')[0]
        if email.lower() in input.lower() or firstHalf.lower() in input.lower():
            raise ValidationError('Password must not contain emails.')

        #Checks to see if the password is in the list of common passwords
        if input.lower() in CommonPasswords:
            raise ValidationError('Must not be a common password.')