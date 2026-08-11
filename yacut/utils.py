import random
import string

from . import MAX_ATTEMPTS_FOR_ID
from .models import URLMap


def generate_random_id():
    symbols = string.ascii_uppercase + string.ascii_lowercase + string.digits
    custom_id = ''
    attempts = 0
    while True:
        custom_id = ''.join(random.choices(symbols, k=6))
        if validation_id(custom_id, URLMap):
            return custom_id
        attempts += 1
        if attempts > MAX_ATTEMPTS_FOR_ID:
            raise RuntimeError("Не удалось сгенерировать уникальный"
                               " идентификатор за 1000 попыток")


def validation_id(custom_id, model):
    existing = model.query.filter_by(short=custom_id).first()
    if existing or custom_id == 'files':
        return False
    return True
