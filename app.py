from flask import Flask
import os
import logging
from datetime import datetime

app = Flask(__name__)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@app.route('/')
def hello():
    return '''
    <html>
        <body>
            <h1>Welcome to DevOps Demo Application</h1>
            <p>Version: 2.0 - Enhanced with Logging</p>
            <p>This is the main application with new features</p>
            <p>Timestamp: ''' + str(datetime.now()) + '''</p>
        </body>
    </html>
    '''

@app.route('/health')
def health():
    logger.info("Health check endpoint called")
    return {'status': 'healthy', 'timestamp': str(datetime.now())}, 200

@app.route('/api/stats')
def stats():
    """New endpoint for application statistics"""
    logger.info("Stats endpoint called")
    return {
        'app': 'DevOps Demo',
        'version': '2.0',
        'timestamp': str(datetime.now()),
        'status': 'operational'
    }, 200

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    logger.info(f"Starting Flask app on port {port}")
    app.run(host='0.0.0.0', port=port, debug=True)
