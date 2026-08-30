from flask import Blueprint, send_from_directory
import os

resources_blueprint = Blueprint('resources', __file__, url_prefix='/resources')

resources_dir = os.path.join(os.getcwd(), 'resources')

@resources_blueprint.route('/img/<path:file_name>/')
def get_image_file(file_name):
    dir_name = os.path.join(resources_dir, 'images')
    return send_from_directory(dir_name, file_name)
