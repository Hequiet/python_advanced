from flask import Flask, jsonify
from prometheus_flask_exporter import PrometheusMetrics
import random

app = Flask(__name__)
metrics = PrometheusMetrics(app)

@app.route('/data/<int:num>')
@metrics.counter(
    'my_flask_request_count', 'Number of requests to this endpoint',
    labels={'status': lambda r: r.status_code}
)
def data(num: int):
    try:
        rand_div_num = [0, 2, 5]
        result = num / random.choice(rand_div_num)
        return jsonify({"message": f"Result {result}"}), 200
    except ZeroDivisionError:
        return jsonify({"message": "You can't divide by zero!"}), 500


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
