from flask import Blueprint, render_template

category_blueprint = Blueprint('category', __name__, url_prefix='/category')

@category_blueprint.route('/list-categories/')
def list_categories():
    return render_template('index.html')