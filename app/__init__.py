import logging
from flask import Flask, jsonify
from flask_cors import CORS
from app.config import Config
from app.services.db_service import DBService

def create_app():
    """
    Application factory to create and configure the Flask app.
    """
    # 1. Initialize Flask app
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Enable CORS
    CORS(app)

    # 2. Configure logging
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )
    logger = logging.getLogger(__name__)

    # 3. Handle MongoDB lifecycle
    @app.before_request
    async def startup():
        await DBService.connect()

    # Note: Flask's teapot or teardown_appcontext can't be easily awaited in all versions
    # but since we use motor, it manages its own pool. 
    # For a production app, we might use a listener for shutdown.
    
    # 4. Register Blueprints
    from app.routes.question_routes import question_bp
    app.register_blueprint(question_bp)

    # 5. Global Error Handlers
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({"error": "Resource not found"}), 404

    @app.errorhandler(500)
    def internal_error(error):
        return jsonify({"error": "Internal server error"}), 500

    @app.route("/health", methods=["GET"])
    def health_check():
        return jsonify({"status": "healthy"}), 200

    return app
