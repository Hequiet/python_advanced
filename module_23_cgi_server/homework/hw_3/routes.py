import json
import os
import re
import time
from wsgiref.simple_server import make_server


class WSGIApplication:
    def __init__(self):
        self.routes = {}

    def route(self, path):
        def decorator(handler):
            param = re.search(r'(<)', path)
            end = path[:param.start()] if param is not None else path
            self.routes[end] = handler
            return handler

        return decorator

    def __call__(self, environ, start_response):
        path = environ.get('PATH_INFO', '/').rstrip('/')
        name_user = path[len("/hello/"):]
        b = re.search(r'(/)', path[1:])
        a = path[:b.end() + 1 if b is not None else len(path)]
        handler = self.routes.get(a)
        if handler:
            try:
                if name_user == '' or a == '/long_task':
                    response_data = handler()
                else:
                    response_data = handler(name_user)

                content_type = 'application/json'
                if isinstance(response_data, str):  # Если строка - это HTML
                    content_type = 'text/html'
                if isinstance(response_data, bytes):  # Изображение
                    content_type = 'image/jpeg'
                status_code = '200 OK'
            except Exception as e:
                response_data = {'error': str(e)}
                status_code = '500 Internal Server Error'

        else:
            response_data = {'error': 'Page not found'}
            status_code = '404 Not Found'
            content_type = 'text/html'
        response_body = json.dumps(response_data)
        headers = [
            ('Content-Type', content_type),
            ('Content-Length', str(len(response_body)))
        ]
        start_response(status_code, headers)
        if isinstance(response_data, dict):
            return [json.dumps(response_data).encode('utf-8')]
        elif isinstance(response_data, str):
            return [response_data.encode('utf-8')]
        elif isinstance(response_data, bytes):
            return [response_data]


app = WSGIApplication()


@app.route("/hello")
def say_hello():
    return {"response": "Hello, world!"}


@app.route("/hello/<name>")
def say_hello_with_name(name: str):
    return {"response": f"Hello, {name}!"}


@app.route("/greet")
def greet_html():
    html_content = """
    <html>
        <head><title>Greeting Page</title></head>
        <body>
            <h1>Welcome to the Greeting Page!</h1>
            <p>This is an HTML response from the server.</p>
            <img src="static/image_1.jpg">
            <img src="static/image_2.jpg">
        </body>
    </html>
    """
    return html_content


@app.route("/static/<path:path>")
def serve_image(path: str):
    image_path = f'static{path}'

    if not os.path.exists(image_path):
        return {'error': 'Image not found'}, 404

    with open(image_path, 'rb') as image_file:
        image_data = image_file.read()

    return image_data


@app.route('/long_task')
def long_task():
    time.sleep(300)
    return {'message': 'We did it!'}


if __name__ == '__main__':
    server = make_server('localhost', 5000, app)
    print("running on: http://127.0.0.1:5000")
    server.serve_forever()
