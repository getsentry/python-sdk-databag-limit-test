from types import SimpleNamespace

import sentry_sdk
from sentry_sdk import capture_exception

from settings import DSN

def before_send(event, hint):
    print("\n\n", event, "\n\n")
    return event

def test_include_local_variables_enabled():
    sentry_sdk.init(
        dsn=DSN,
        include_local_variables=True,
        debug=True,
        before_send=before_send,
    )

    def foo():
        namespace = SimpleNamespace()
        q = 1
        w = 2
        e = 3
        r = 4
        t = 5
        y = 6
        u = 7
        i = 8
        o = 9
        p = 10
        a = 11
        s = 12
        str((q, w, e, r, t, y, u, i, o, p, a, s))  # use variables for linter
        namespace.d = {1: 2}
        print(namespace.d[1] / 0)

        # Appearances of variables after the main statement don't affect order
        print(q)
        print(s)

    try:
        foo()
    except Exception:
        capture_exception()


def main():
    test_include_local_variables_enabled()

    sentry_sdk.serializer.MAX_DATABAG_DEPTH = 100
    sentry_sdk.serializer.MAX_DATABAG_BREADTH = 100

    test_include_local_variables_enabled()

if __name__ == '__main__':
    main()
