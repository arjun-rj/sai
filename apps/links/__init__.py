from flask import Blueprint, render_template

bp = Blueprint('links', __name__, template_folder='templates')


@bp.route('/')
def links_index():
    return render_template('links.html')
