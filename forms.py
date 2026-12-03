from flask_wtf import FlaskForm
from wtforms import PasswordField, StringField, SubmitField, HiddenField, SelectField
from wtforms.validators import (
    DataRequired,
    EqualTo,
    Length,
    Regexp,
)

# inherit form validation and handling from FlaskForm
class RegistrationForm(FlaskForm):
    username = StringField(
        "Username",
        # removes spaces from start and end of username
        filters=[lambda value: value.strip() if value else value],
        validators=[
            DataRequired(),
            Length(min=3, max=50),
            Regexp(
                # allows only letters, numbers and underscores
                r"^[A-Za-z0-9_]+$",
                message="Use letters, numbers and underscores only.",
            ),
        ],
    )

    password = PasswordField(
        "Password",
        # require password between length of 12 and 128 characters
        validators=[DataRequired(), Length(min=12, max=128)],
    )

    # requires confirmation that re-entered password matches initial
    confirm_password = PasswordField(
        "Confirm password",
        validators=[
            DataRequired(),
            EqualTo("password", message="Passwords must match."),
        ],
    )

    submit = SubmitField("Create account")

class LoginForm(FlaskForm):
    username = StringField(
        "Username",
        filters=[lambda value: value.strip() if value else value],
        validators=[DataRequired(), Length(max=50)],
    )

    password = PasswordField(
        "Password",
        validators=[DataRequired(), Length(max=128)],
    )

    submit = SubmitField("Log in")

class SongRatingForm(FlaskForm):
    track_id = HiddenField(
        validators=[DataRequired()]
    )
    
    score = SelectField(
        "Your rating",
        choices=[(1, "1"), (2, "2"), (3, "3"), (4, "4"), (5, "5")],
        coerce=int,
        validators=[DataRequired()]
    )

    submit = SubmitField("Save score")

class LogoutForm(FlaskForm):
    submit = SubmitField("Log out")