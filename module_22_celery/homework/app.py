import os

from flask import Flask, request, jsonify
from celery_tasks import blur_single_img, app as celery_app
from celery import group

app = Flask(__name__)
UPLOAD_FOLDER = './uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route('/blur', methods=['POST'])
def blur():
    if 'images' not in request.files:
        return jsonify({"Error": "No images"}), 400

    image_files = request.files.getlist('images')
    images_paths = list()
    for file in image_files:
        if file.filename == '':
            return jsonify({"Error": "Image empty"}), 400
        file_name = file.filename
        path = os.path.join(UPLOAD_FOLDER, file_name)
        file.save(path)
        images_paths.append(path)

    task_group = group(blur_single_img.s(image_path) for image_path in images_paths)
    result = task_group.apply_async()
    result.save()
    return jsonify({'group_id': result.id}), 202


@app.route('/status/<group_id>', methods=['GET'])
def get_status(group_id):
    result = celery_app.GroupResult.restore(group_id)

    if not result:
        return jsonify({"Error": "Group not found"}), 404

    completed = sum(1 for subtask in result.children if subtask.ready())
    total = len(result.children)

    if result.ready():
        return jsonify({
            'status': 'success',
            'progress': {
                'completed': completed,
                'total': total}
        }), 200
    else:
        return jsonify({
            'status': 'processing',
            'progress': {
                'completed': completed,
                'total': total
            }
        }), 202


if __name__ == '__main__':
    app.run(debug=True)
