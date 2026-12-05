from pyramid.config import Configurator
from pyramid.response import Response
from samples import features, sections


def welcome(request):
    return Response("Hello World!")


config = Configurator()

for s in sections:
    for f in features:
        route_name = f"static-{s}-{f}"
        config.add_route(route_name, f"/{s}/{f}")
        config.add_view(welcome, route_name=route_name)

for f in features:
    route_name = f"seo-{f}"
    config.add_route(route_name, f"/{{locale:(en|ru)}}/{f}")
    config.add_view(welcome, route_name=route_name)

for f in features:
    route_name = f"dynamic-{f}"
    config.add_route(route_name, f"/{{user}}/{{repo}}/{f}")
    config.add_view(welcome, route_name=route_name)

main = config.make_wsgi_app()
