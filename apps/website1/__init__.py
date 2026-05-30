from flask import Blueprint, render_template

bp = Blueprint('website1', __name__, template_folder='templates')


@bp.route('/')
def site_index():
    return render_template('site1.html')
