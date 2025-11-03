from application import app
import os
from application.models import *  # Ensure models are imported for migrations

if __name__ == "__main__":
    app.run(os.environ.get('DEBUG', 'False').lower() in ('true', '1', 't'))