from flask import flash, redirect, render_template, request

from . import app, db
from .forms import FileForm, LinkForm
from .models import Files, URLMap
from .utils import generate_random_id, validation_id
from .yadisk import async_upload_file_to_disk


@app.route('/files', methods=['GET', 'POST'])
async def upload_files_view():
    host = request.host_url
    form = FileForm()
    uploaded_files = []
    if form.validate_on_submit():
        files = form.files.data
        results = await async_upload_file_to_disk(files)
        for filename, link in results:
            file = Files(
                filename=filename,
                link=link
            )
            db.session.add(file)
            db.session.commit()
            while True:
                custom_id = generate_random_id()
                if validation_id(custom_id, URLMap):
                    break
            full_short_link = host + custom_id
            link = URLMap(
                original=link,
                short=custom_id
            )
            db.session.add(link)
            uploaded_files.append({'filename': filename,
                                   'link': full_short_link})
        db.session.commit()
    return render_template('upload_file.html',
                           form=form,
                           uploaded_files=uploaded_files)


@app.route('/', methods=['GET', 'POST'])
def index_view():
    host = request.host_url
    form = LinkForm()
    if form.validate_on_submit():
        custom_id = form.custom_id.data
        if not custom_id:
            while True:
                custom_id = generate_random_id()
                if validation_id(custom_id, URLMap):
                    break
        else:
            if not validation_id(custom_id, URLMap):
                flash('Предложенный вариант короткой ссылки уже существует.')
                return render_template('add_link.html', form=form)
        link = URLMap(
            original=form.original_link.data,
            short=custom_id
        )
        db.session.add(link)
        db.session.commit()
        full_short = host + custom_id
        return render_template('add_link.html',
                               short_url=full_short,
                               form=form)

    return render_template('add_link.html', form=form)


@app.route('/<string:short_id>')
def get_original_link(short_id):
    link = URLMap.query.filter_by(short=short_id).first_or_404()
    return redirect(link.original)
