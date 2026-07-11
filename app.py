"""
Autonomous Deployment Demo Application
Shows real-time deployment info and commit details
"""

from flask import Flask, jsonify, render_template
from datetime import datetime
import os
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# Environment configuration
APP_VERSION = os.getenv('APP_VERSION', '1.0.0')
COMMIT_HASH = os.getenv('COMMIT_HASH', 'local-dev')
ENVIRONMENT = os.getenv('ENVIRONMENT', 'development')
BUILD_TIMESTAMP = os.getenv('BUILD_TIMESTAMP', datetime.now().isoformat())


@app.route('/', methods=['GET'])
def index():
    """Main dashboard showing deployment status and info"""
    deployment_info = {
        'app_name': 'Autonomous Deployment Demo',
        'version': APP_VERSION,
        'environment': ENVIRONMENT,
        'commit': COMMIT_HASH[:7],
        'deployed_at': BUILD_TIMESTAMP,
        'uptime_timestamp': datetime.now().isoformat(),
        'status': 'operational'
    }

    logger.info(f"Dashboard accessed - Version {APP_VERSION}, Commit {COMMIT_HASH[:7]}")
    return render_template('index.html', data=deployment_info)


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint for orchestration platforms"""
    return jsonify({
        'status': 'healthy',
        'version': APP_VERSION,
        'timestamp': datetime.now().isoformat()
    }), 200


@app.route('/api/info', methods=['GET'])
def info():
    """Detailed application info endpoint (useful for monitoring)"""
    return jsonify({
        'app_name': 'Autonomous Deployment Demo',
        'version': APP_VERSION,
        'commit': COMMIT_HASH,
        'environment': ENVIRONMENT,
        'built_at': BUILD_TIMESTAMP,
        'current_time': datetime.now().isoformat(),
        'python_version': os.getenv('PYTHON_VERSION', 'Python 3.11'),
        'docker_image': os.getenv('DOCKER_IMAGE', 'local-build')
    }), 200


@app.route('/api/metrics', methods=['GET'])
def metrics():
    """Simple metrics endpoint"""
    return jsonify({
        'requests_served': 'see logs',
        'service_uptime': 'application running',
        'deployment_ready': True
    }), 200


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors gracefully"""
    return jsonify({
        'error': 'Not Found',
        'message': 'The requested resource does not exist',
        'status': 404
    }), 404


@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors gracefully"""
    logger.error(f"Server error: {error}")
    return jsonify({
        'error': 'Internal Server Error',
        'message': 'An unexpected error occurred',
        'status': 500
    }), 500


if __name__ == '__main__':
    logger.info(f"Starting application - Version {APP_VERSION}")
    logger.info(f"Environment: {ENVIRONMENT}")
    logger.info(f"Commit: {COMMIT_HASH}")

    # Development settings
    app.run(
        host='0.0.0.0',
        port=int(os.getenv('PORT', 5000)),
        debug=ENVIRONMENT == 'development'
    )
