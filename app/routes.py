from flask import Blueprint, render_template, request
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from app.strength_checker import check_strength

main = Blueprint('main', __name__)

limiter = Limiter(
    get_remote_address,
    default_limits=["10 per minute"]
)

@main.route('/', methods=['GET', 'POST'])
@limiter.limit("5 per minute")
def index():
    result = None

    if request.method == 'POST':
        password = request.form.get('password', '')
        if password:
            result = check_strength(password)

    return render_template('index.html', result=result)
