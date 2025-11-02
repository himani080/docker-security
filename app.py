from flask import Flask, jsonify
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    handlers=[logging.StreamHandler()]
)

app = Flask(__name__)

@app.route('/')
def hello():
    app.logger.info('Received request to root endpoint')
    return 'Hello from docker-security sample app!'

@app.route('/health')
def health():
    return jsonify({"status": "healthy", "service": "docker-security"}), 200

if __name__ == '__main__':
    app.logger.info('Starting Flask application...')
    app.run(host='0.0.0.0', port=8080)
