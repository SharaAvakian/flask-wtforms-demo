from flask import Flask, render_template, redirect, url_for, request
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, HiddenField, SubmitField
from wtforms.validators import DataRequired, Email, Length
import email_validator
from flask_bootstrap import Bootstrap5

'''
Red underlines? Install the required packages first: 
Open the Terminal in PyCharm (bottom left). 

On Windows type:
python -m pip install -r requirements.txt

On MacOS type:
pip3 install -r requirements.txt

This will install the packages from requirements.txt for this project.
'''

app = Flask(__name__)
bootstrap = Bootstrap5()
bootstrap.init_app(app)

app.config['SECRET_KEY'] = 'your-super-secret-key-123'

class LoginForm(FlaskForm):
    from_id = HiddenField()
    to_id = HiddenField()
    username = StringField('Username', validators=[DataRequired(message='Email is required'), Email(message='Please enter a valid email')])
    password = PasswordField('Password', validators=[DataRequired(message='Password is required'),Length(min=8,message='Password must be at least 8 characters')])

    submit = SubmitField('Login')




@app.route('/')
def index():
    return redirect(url_for('login'))

@app.route("/login", methods=["POST","GET"])
def login():
    form = LoginForm()
    form_valid =form.validate_on_submit()
    if form_valid:
        username = form.username.data
        password = form.password.data
        hidden_id = form.from_id.data
        print(f"User: {username}, Password: {password}, ID: {hidden_id}")
        print(form)
        print(form.username.data)
        print(form.password
              .data)
        print(form_valid)
        return render_template('success.html', form=form)
    return render_template('login.html', form=form)


@app.route("/denied")
def denied():
    pass


if __name__ == '__main__':
    app.run(debug=True, port=5000,)
