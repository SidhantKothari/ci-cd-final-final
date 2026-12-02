"""Counter service routes."""
from flask import jsonify, url_for
from service import app
from service.common import status

COUNTERS = {}


@app.route("/")
def index():
    """Welcome message."""
    app.logger.info("Request for index page")
    return jsonify(name="Counter REST API Service", version="1.0")


@app.route("/health")
def health():
    """Health check used by OpenShift probes."""
    return jsonify(status="OK"), status.HTTP_200_OK


@app.route("/counters/<name>", methods=["POST"])
def create_counters(name):
    """Create a counter."""
    app.logger.info("Request to Create counter: %s", name)
    if name in COUNTERS:
        return jsonify(error=f"Counter {name} already exists"), status.HTTP_409_CONFLICT
    COUNTERS[name] = 0
    location_url = url_for("read_counters", name=name, _external=True)
    return (jsonify(name=name, counter=0), status.HTTP_201_CREATED,
            {"Location": location_url})


@app.route("/counters/<name>", methods=["GET"])
def read_counters(name):
    """Read a counter."""
    app.logger.info("Request to Read counter: %s", name)
    if name not in COUNTERS:
        return jsonify(error=f"Counter {name} does not exist"), status.HTTP_404_NOT_FOUND
    return jsonify(name=name, counter=COUNTERS[name])


@app.route("/counters/<name>", methods=["PUT"])
def update_counters(name):
    """Increment a counter."""
    app.logger.info("Request to Update counter: %s", name)
    if name not in COUNTERS:
        return jsonify(error=f"Counter {name} does not exist"), status.HTTP_404_NOT_FOUND
    COUNTERS[name] += 1
    return jsonify(name=name, counter=COUNTERS[name])


@app.route("/counters/<name>", methods=["DELETE"])
def delete_counters(name):
    """Delete a counter."""
    app.logger.info("Request to Delete counter: %s", name)
    COUNTERS.pop(name, None)
    return "", status.HTTP_204_NO_CONTENT
