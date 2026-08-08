import random
import string


def generate_random_id():
    symbols = string.ascii_uppercase + string.ascii_lowercase + string.digits
    return ''.join(random.choices(symbols, k=6))


def validation_id(custom_id, model):
    existing = model.query.filter_by(short=custom_id).first()
    if existing or custom_id == 'files':
        return False
    return True
