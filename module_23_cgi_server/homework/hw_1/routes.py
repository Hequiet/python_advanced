import json
import re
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
        a = path[:len("/hello/")]
        handler = self.routes.get(path[:len("/hello/")])
        if handler:
            try:
                if name_user == '':
                    response_data = handler()
                else:
                    response_data = handler(name_user)
                status_code = '200 OK'
            except Exception as e:
                response_data = {'error': str(e)}
                status_code = '500 Internal Server Error'
        else:
            response_data = {'error': 'Page not found'}
            status_code = '404 Not Found'
        response_body = json.dumps(response_data)
        headers = [
            ('Content-Type', 'application/json'),
            ('Content-Length', str(len(response_body)))
        ]
        start_response(status_code, headers)
        return [response_body.encode('utf-8')]


app = WSGIApplication()


@app.route("/hello")
def say_hello():
    return {"response": "Hello, world!"}


@app.route("/hello/<name>")
def say_hello_with_name(name: str):
    return {"response": f"Hello, {name}!"}


if __name__ == '__main__':
    server = make_server('localhost', 5000, app)
    print("running on: http://127.0.0.1:5000")
    server.serve_forever()
