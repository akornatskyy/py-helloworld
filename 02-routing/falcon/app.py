import falcon
from samples import features, sections


class Welcome:
    def on_get(self, req, resp, **route_args):
        resp.status = falcon.HTTP_200
        resp.text = "Hello World!"


main = falcon.App(media_type="text/plain")

for s in sections:
    for f in features:
        main.add_route(f"/{s}/{f}", Welcome())

for f in features:
    main.add_route(f"/{{locale}}/{f}", Welcome())

for f in features:
    main.add_route(f"/{{locale}}/{{repo}}/{f}", Welcome())
