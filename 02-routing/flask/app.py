from flask import Flask
from samples import features, sections

main = Flask(__name__)


def welcome(**route_args):
    return "Hello World!"


for s in sections:
    for f in features:
        main.route(f"/{s}/{f}")(welcome)

for f in features:
    main.route(f"/<locale>/{f}")(welcome)

for f in features:
    main.route(f"/<user>/<repo>/{f}")(welcome)
