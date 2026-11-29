from datetime import datetime

from config import router as r


def welcome(environ, start_response):
    start_response("200 OK", [("Content-type", "text/html")])
    return [f"Welcome!  <a href='{r.path_for('now')}'>Server Time</a>"]


def server_time(environ, start_response):
    start_response("200 OK", [("Content-type", "text/plain")])
    return [f"The server time is: {datetime.now()}"]


def not_found(environ, start_response):
    start_response("404 Not Found", [("Content-Type", "text/plain")])
    return ["Not Found: " + environ["routing.kwargs"]["url"]]
