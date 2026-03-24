from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, SelectField, TextAreaField, FileField
from wtforms.validators import DataRequired

class LoginForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Login')

class AddProductForm(FlaskForm):
    name = StringField('Product Name', validators=[DataRequired()])
    skin_type = SelectField('Skin Type', choices=[('oily', 'Oily'), ('dry', 'Dry'), ('combination', 'Combination')], validators=[DataRequired()])
    description = TextAreaField('Description', validators=[DataRequired()])
    benefits = TextAreaField('Benefits', validators=[DataRequired()])
    image = FileField('Product Image', validators=[DataRequired()])
    submit = SubmitField('Add Product')

