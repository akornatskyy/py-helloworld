import cProfile as profile
import os
import sys
from pstats import Stats
from timeit import repeat

from samples import items, user

path = os.path.join(os.getcwd(), os.path.dirname(__file__))

frameworks = ["django", "jinja2", "tornado", "wheezy.template"]
frameworks += ["mako"]
frameworks = sorted(frameworks)


def run(name, ctx, number=5000):
    print(f"\n{name:<16}   msec      rps  tcalls  funcs", flush=True)
    for framework in frameworks:
        sys.path[0] = os.path.join(path, framework)
        os.chdir(os.path.join(path, framework))
        if not os.path.exists(name):
            print(f"{framework:<22} not available", flush=True)
            continue
        try:
            main = __import__("app", None, None, ["main"]).main
            render = main(name)
            f = lambda render=render: render(ctx)
            # time = timeit(f, number=number)
            time = min(repeat(f, number=number))
            st = Stats(profile.Profile().runctx("f()", globals(), locals()))
            print(
                f"{framework:<16} {1000 * time:6.0f} {number / time:8.0f} {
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
            print(f"{framework:<22} not installed", flush=True)
        sys.modules.pop("app", None)


def run_batch(ctx):
    print("\nlen(items) == {}".format(len(ctx["items"])))
    run("01-initial", ctx)
    run("02-include", ctx)
    run("03-extends", ctx)
    run("04-preprocess", ctx)


if __name__ == "__main__":
    run_batch({"user": user, "items": []})
    run_batch({"user": user, "items": items})
    run_batch({"user": user, "items": items * 5})
