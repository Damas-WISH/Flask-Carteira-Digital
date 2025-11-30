from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, FloatField, SelectField, DateField
from wtforms.validators import DataRequired, Email, EqualTo, Length, Optional

class LoginForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email(), Length(max=180)])
    password = PasswordField('Senha', validators=[DataRequired()])
    submit = SubmitField('Entrar')

class RegisterForm(FlaskForm):
    name = StringField('Nome', validators=[DataRequired(), Length(max=140)])
    email = StringField('Email', validators=[DataRequired(), Email(), Length(max=180)])
    password = PasswordField('Senha', validators=[DataRequired(), Length(min=6)])
    password2 = PasswordField('Repita a senha', validators=[DataRequired(), EqualTo('password')])
    submit = SubmitField('Criar conta')

class TransactionForm(FlaskForm):
    title = StringField('Descrição', validators=[DataRequired(), Length(max=140)])
    amount = FloatField('Valor', validators=[DataRequired()])
    type = SelectField('Tipo', choices=[('entrada','Entrada'), ('gasto','Gasto'), ('investimento','Investimento')], validators=[DataRequired()])
    category = StringField('Categoria', validators=[Optional(), Length(max=64)])
    date = DateField('Data', validators=[Optional()], format='%Y-%m-%d')
    submit = SubmitField('Salvar')
