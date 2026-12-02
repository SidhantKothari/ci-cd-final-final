"""Counter service package."""
import logging
from flask import Flask

app = Flask(__name__)

# Send Flask logs through gunicorn's handlers so they show in `oc logs`
gunicorn_logger = logging.getLogger("gunicorn.error")
if gunicorn_logger.handlers:
    app.logger.handlers = gunicorn_logger.handlers
    app.logger.setLevel(gunicorn_logger.level)

from service import routes  # noqa: E402,F401

app.logger.info("*" * 70)
app.logger.info("  S E R V I C E   R U N N I N G  (SERVICERUNNING) ")
app.logger.info("  Listening on port 8000")
app.logger.info("*" * 70)
