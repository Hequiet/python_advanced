import os

from flask import Flask, request, jsonify
from celery_tasks import blur_img_celery



app = Flask(__name__)
UPLOAD_FOLDER = './uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route('/blur', methods=['POST'])
def blur():
    if 'images' not in request.files:
        return jsonify({"Error":"No images"}), 400

    image_files = request.files.getlist('images')
    images_paths = list()
    for file in image_files:
        if file.filename == '':
            return jsonify({"Error":"Image empty"}), 400
        file_name = file.filename
        path = os.path.join(UPLOAD_FOLDER, file_name)
        file.save(path)
        images_paths.append(path)

    group_task = blur_img_celery.delay(images_paths)
    return jsonify({'group_id': group_task.id}), 202



if __name__ == '__main__':
    app.run(debug=True)
