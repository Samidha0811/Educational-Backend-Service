from app import create_app
from app.config import Config

app = create_app()

if __name__ == "__main__":
    # Validate configuration before starting
    try:
        Config.validate()
        print(f"Starting Intucate Task Backend on port {Config.PORT}...")
        app.run(host="0.0.0.0", port=Config.PORT, debug=Config.DEBUG)
    except ValueError as e:
        print(f"Configuration Error: {e}")
    except Exception as e:
        print(f"Failed to start application: {e}")
