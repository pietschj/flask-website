import os
from flask import Blueprint, current_app, render_template, request, redirect, url_for, flash
from werkzeug.utils import secure_filename

main = Blueprint('main', __name__)

ALLOWED_EXT = {'png', 'jpg', 'jpeg', 'gif', 'webp'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXT

@main.route('/', methods=['GET'])
def index():
    upload_folder = current_app.config['UPLOAD_FOLDER']
    files = sorted(os.listdir(upload_folder)) if os.path.exists(upload_folder) else []
    files = [url_for('static', filename=f'uploads/{fn}') for fn in files]
    return render_template('index.html', images=files)

@main.route('/upload', methods=['POST'])
def upload():
    if 'image' not in request.files:
        return "no file part", 400
    file = request.files['image']
    if file.filename == '':
        return "no selected file", 400
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        save_path = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
        file.save(save_path)
        return "uploaded", 201
    return "invalid file type", 400

@main.route('/<path:path>')
def catch_all(path):
    return render_template('404.html'), 404