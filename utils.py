from flask import jsonify, Response


def make_response(data, status=200):
    return jsonify(data), status


def error_response(message, status=400):
    return jsonify({"error": message}), status