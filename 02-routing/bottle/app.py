from bottle import default_app, route
from samples import features, sections


def index(**route_args):
    return "Hello World!"


for s in sections:
    for f in features:
        route(f"/{s}/{f}")(index)

for f in features:
    route(f"/<locale:re:(en|ru)>/{f}")(index)

for f in features:
    route(f"/<user>/<repo>/{f}")(index)


main = default_app()
