import logging
import random
from flask import Flask
from prometheus_flask_exporter import PrometheusMetrics
import logging_loki
import os

app = Flask(__name__)

# Configure Prometheus metrics
metrics = PrometheusMetrics(app)

# Configure Loki logging
loki_url = os.environ.get('LOKI_URL', 'http://loki:3100/loki/api/v1/push')
handler = logging_loki.LokiHandler(
    url=loki_url,
    tags={"app": "order-service"},
    version="1",
)

logger = logging.getLogger("order-service")
logger.setLevel(logging.DEBUG)
logger.addHandler(handler)

@app.route('/order')
def create_order():
    if random.random() < 0.2:
        logger.error("Failed to connect to downstream payment service", extra={"tags": {"level": "error"}})
        return "Internal Server Error", 500
    
    logger.info("Order created successfully", extra={"tags": {"level": "info"}})
    return "Order OK", 200

@app.route('/')
def index():
    return "OK", 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
