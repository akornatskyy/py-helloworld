from bottle import default_app, route


@route("/welcome")
def index():
    return "Hello World!"


main = default_app()
