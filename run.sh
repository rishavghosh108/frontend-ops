export PYTHONDONTWRITEBYTECODE=1
export PYTHONUNBUFFERED=1

python3 -m venv .venv
source .venv/bin/activate

# pip install -r requirements.txt

export FLASK_APP=application/server.py

flask db init # -d core/migrations/
flask db migrate -m "Initial migration." # -d core/migrations/
flask db upgrade # -d core/migrations/

gunicorn -c gunicorn_config.py application.server:app