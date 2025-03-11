from flask import Flask, request, render_template_string
import html

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Title</title>
</head>
<body>
  {user_input}
</body>
</html>
"""



@app.route('/')
def index():
    user_input = request.args.get('input', '')
    safe_user_input = html.escape(user_input)
    return render_template_string(
        HTML.format(user_input=safe_user_input),
        headers={'Content-Security-Policy': "default-src 'self'; script-src 'self';"}
    )
if __name__ == '__main__':
    app.run(debug=True)
