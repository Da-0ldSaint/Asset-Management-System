from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, DateField, FloatField, SelectField, FileField
from wtforms.validators import DataRequired, Length, ValidationError
from flask_wtf.file import FileAllowed

class LoginForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired(), Length(min=4, max=50)])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Login')

class AssetForm(FlaskForm):
    asset_id = StringField('Asset ID', validators=[DataRequired(), Length(max=50)])
    description = StringField('Description', validators=[DataRequired(), Length(max=255)])
    purchase_date = DateField('Purchase Date', validators=[DataRequired()], format='%Y-%m-%d')
    cost = FloatField('Cost', validators=[DataRequired()])
    purchased_from = StringField('Purchased From', validators=[Length(max=100)])
    model = StringField('Model', validators=[Length(max=100)])
    brand = StringField('Brand', validators=[Length(max=100)])
    serial_number = StringField('Serial Number', validators=[Length(max=100)])
    site = StringField('Site', validators=[Length(max=100)])
    location = StringField('Location', validators=[Length(max=100)])
    category = StringField('Category', validators=[Length(max=50)])
    department = StringField('Department', validators=[Length(max=50)])
    photo = FileField('Asset Photo', validators=[FileAllowed(['jpg', 'png', 'jpeg'], 'Images only!')])
    submit = SubmitField('Save Asset')
