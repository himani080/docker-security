from flask import Flask, jsonify
import logging
import socket
import platform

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
    # Get container/system info
    hostname = socket.gethostname()
    container_id = hostname[:12]  # Docker container IDs are 12 chars
    platform_info = platform.platform()
    
    # HTML with inline styles for simplicity
    html = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Hello DevOps</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                background: #f0f2f5;
                margin: 0;
                padding: 20px;
                display: flex;
                justify-content: center;
                align-items: center;
                min-height: 100vh;
            }}
            .container {{
                background: white;
                padding: 2rem;
                border-radius: 8px;
                box-shadow: 0 2px 4px rgba(0,0,0,0.1);
                max-width: 600px;
                width: 100%;
            }}
            h1 {{
                color: #2c3e50;
                text-align: center;
                margin-bottom: 2rem;
                font-size: 2.5rem;
            }}
            .info-grid {{
                display: grid;
                gap: 1rem;
                grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            }}
            .info-item {{
                background: #f8f9fa;
                padding: 1rem;
                border-radius: 4px;
                border-left: 4px solid #3498db;
            }}
            .label {{
                color: #666;
                font-size: 0.9rem;
                margin-bottom: 0.5rem;
            }}
            .value {{
                color: #2c3e50;
                font-weight: bold;
            }}
            .status {{
                display: inline-block;
                padding: 0.5rem 1rem;
                background: #27ae60;
                color: white;
                border-radius: 20px;
                margin-top: 1rem;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>👋 Hello DevOps!</h1>
            <div class="info-grid">
                <div class="info-item">
                    <div class="label">Container ID</div>
                    <div class="value">{container_id}</div>
                </div>
                <div class="info-item">
                    <div class="label">Hostname</div>
                    <div class="value">{hostname}</div>
                </div>
                <div class="info-item">
                    <div class="label">Platform</div>
                    <div class="value">{platform_info}</div>
                </div>
            </div>
            <div style="text-align: center;">
                <div class="status">Service Running</div>
            </div>
        </div>
    </body>
    </html>
    """
    return html

@app.route('/health')
def health():
    return jsonify({"status": "healthy", "service": "docker-security"}), 200

if __name__ == '__main__':
    app.logger.info('Starting Flask application...')
    app.run(host='0.0.0.0', port=8080)
