import cProfile as profile
import os
import sys
import warnings
from io import BytesIO
from pstats import Stats
from timeit import repeat

warnings.filterwarnings(
    "ignore",
    message="pkg_resources is deprecated as an API",
    category=UserWarning,
)

environ = {
    "HTTP_ACCEPT": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "HTTP_ACCEPT_CHARSET": "ISO-8859-1,utf-8;q=0.7,*;q=0.3",
    "HTTP_ACCEPT_ENCODING": "gzip,deflate,sdch",
    "HTTP_ACCEPT_LANGUAGE": "uk,en-US;q=0.8,en;q=0.6",
    "HTTP_CACHE_CONTROL": "max-age=0",
    "HTTP_CONNECTION": "keep-alive",
    "HTTP_HOST": "127.0.0.1:8080",
    "HTTP_USER_AGENT": "Mozilla/5.0 (X11; Linux i686)",
    "PATH_INFO": "/welcome",
    "QUERY_STRING": "",
    "REMOTE_ADDR": "127.0.0.1",
    "REQUEST_METHOD": "GET",
    "REQUEST_URI": "/welcome",
    "SCRIPT_NAME": "",
    "SERVER_NAME": "localhost",
    "SERVER_PORT": "8080",
    "SERVER_PROTOCOL": "HTTP/1.1",
    "uwsgi.node": "localhost",
    "uwsgi.version": "1.2.6",
    "wsgi.errors": None,
    "wsgi.file_wrapper": None,
    "wsgi.input": BytesIO(b""),
    "wsgi.multiprocess": False,
    "wsgi.multithread": False,
    "wsgi.run_once": False,
    "wsgi.url_scheme": "http",
    "wsgi.version": (1, 0),
}

frameworks = ["bottle", "falcon", "pyramid", "wheezy.web", "wsgi"]
# slow
frameworks += ["bobo", "django", "flask"]
# very slow
# frameworks += ["cherrypy"]
frameworks = sorted(frameworks)


def start_response(status, headers, exec_info=None):
    assert status == "200 OK"


def run(number=10000):
    path = os.path.dirname(__file__)
    print("              msec      rps  tcalls  funcs", flush=True)
    for framework in frameworks:
        sys.path[0] = os.path.join(path, framework)
        try:
            main = __import__("app", None, None, ["main"]).main
            f = lambda main=main: list(main(environ.copy(), start_response))
            # time = timeit(f, number=number)
            time = min(repeat(f, number=number))
            st = Stats(profile.Profile().runctx("f()", globals(), locals()))
            print(
                f"{framework:<11} {1000 * time:6.0f} {number / time:8.0f} {
                    st.total_calls:7d} {len(st.stats):6d}",
                flush=True,
            )
            if 0:
                st = Stats(
                    profile.Profile().runctx(
                        "timeit(f, number=number)", globals(), locals()
                    )
                )
                st.strip_dirs().sort_stats("time").print_stats(10)
        except ImportError:
            print(f"{framework:<20} not installed", flush=True)
        sys.modules.pop("app", None)
        modules = [m for m in sys.modules if m.endswith("helloworld")]
        for m in modules:
            del sys.modules[m]


if __name__ == "__main__":
    run()
