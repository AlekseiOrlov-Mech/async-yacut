import re
from http import HTTPStatus

from flask import jsonify, request

from . import app, db
from .error_handlers import InvalidAPIUsage
from .models import URLMap
from .utils import generate_random_id, validation_id

MAX_LENGTH_CUSTOM_ID = 16


@app.route('/api/id/', methods=['GET', 'POST'])
def api_index_view():
    host = request.host_url
    data = request.get_json(silent=True)
    if data is None:
        raise InvalidAPIUsage("Отсутствует тело запроса")
    if 'url' not in data:
        raise InvalidAPIUsage("\"url\" является обязательным полем!")

    original_link = data['url']
    custom_id = data.get('custom_id')

    if (custom_id and
        (not re.match(r'^[A-Za-z0-9]+$', custom_id)
            or len(custom_id) > MAX_LENGTH_CUSTOM_ID)):
        raise InvalidAPIUsage("Указано недопустимое имя для короткой ссылки")

    if not custom_id:
        custom_id = generate_random_id()
    else:
        if not validation_id(custom_id, URLMap):
            raise InvalidAPIUsage("Предложенный вариант"
                                  " короткой ссылки уже существует.")

    link = URLMap(
        original=original_link,
        short=custom_id
    )
    db.session.add(link)
    db.session.commit()

    full_short = host + custom_id
    return jsonify({
        'url': original_link,
        'short_link': full_short
    }), HTTPStatus.CREATED


@app.route('/api/id/<string:short_id>/')
def api_get_original_link(short_id):
    link = URLMap.query.filter_by(short=short_id).first()
    if link is None:
        return (jsonify({'message': 'Указанный id не найден'}),
                HTTPStatus.NOT_FOUND)
    return jsonify({'url': link.original}), HTTPStatus.OK
