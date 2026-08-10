from flask_wtf import FlaskForm
from flask_wtf.file import FileRequired, MultipleFileField
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired, Length, Optional


class LinkForm(FlaskForm):
    original_link = StringField(
        validators=[
            DataRequired(message='Обязательное поле'),
        ]
    )
    custom_id = StringField(
        validators=[
            Optional(),
            Length(max=16,
                   message='Длина идентификатора '
                   'не должна превышать 16 символов')
        ]
    )
    submit = SubmitField('Создать')


class FileForm(FlaskForm):

    files = MultipleFileField('Выберите файлы', validators=[
        FileRequired('Выберите хотя бы один файл')])

    submit = SubmitField('Загрузить')
