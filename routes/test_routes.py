from flask import Blueprint, jsonify

test_routes = Blueprint('test_routes', __name__)

@test_routes.route("/")
def home():
    return jsonify({"message": "Adaptive Test System Running"})


@test_routes.route("/start-test", methods=["POST"])
def start_test():
    return jsonify({"message": "Test session started"})