import cProfile as profile
import os
import sys
import warnings
from pstats import Stats
from timeit import repeat

warnings.filterwarnings(
    "ignore",
    message="pkg_resources is deprecated as an API",
    category=UserWarning,
)

from samples import environ

path = os.path.join(os.getcwd(), os.path.dirname(__file__))

frameworks = ["wheezy.web"]
frameworks += ["django", "flask"]
frameworks = sorted(frameworks)


def start_response(status, headers, exec_info=None):
    assert status == "200 OK"


def run(name, wrapper, number=2000):
    path = os.path.dirname(__file__)
    print(f"\n{name:<11}   msec      rps  tcalls  funcs", flush=True)
    for framework in frameworks:
        sys.path[0] = os.path.join(path, framework)
        os.chdir(os.path.join(path, framework))
        try:
            if name == "pylibmc":
                import pylibmc  # noqa: F401
            main = __import__("app", None, None, ["main"]).main
            f = lambda main=main: wrapper(main)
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
            print(f"{framework:<15} not installed", flush=True)
        sys.modules.pop("app", None)


def build_wrapper(path_info):
    def wrapper(main):
        e = environ.copy()
        e["PATH_INFO"] = e["REQUEST_URI"] = path_info
        list(main(e, start_response))

    return wrapper


def run_batch(name):
    print(f"\n{name}", flush=True)
    run("welcome", build_wrapper("/welcome"))
    run("memory", build_wrapper("/memory"))
    run("pylibmc", build_wrapper("/pylibmc"))
    run("memcache", build_wrapper("/memcache"))


if __name__ == "__main__":
    run_batch("no gzip")
    environ["HTTP_ACCEPT_ENCODING"] = "gzip,deflate,sdch"
    run_batch("gzip")
