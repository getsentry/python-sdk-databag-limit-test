import sentry_sdk
from sentry_sdk import capture_exception

from settings import DSN

def before_send(event, hint):
    print("\n\n", event, "\n\n")
    return event

def test_databag_depth_stripping():
    sentry_sdk.init(
        dsn=DSN,
        debug=True,
        before_send=before_send,
    )

    value = ["a"]
    for _ in range(100000):
        value = [value]

    try:
        a = value  # noqa
        1 / 0
    except Exception:
        capture_exception()


def main():
    test_databag_depth_stripping()

    sentry_sdk.serializer.MAX_DATABAG_DEPTH = 100
    sentry_sdk.serializer.MAX_DATABAG_BREADTH = 100

    test_databag_depth_stripping()

if __name__ == '__main__':
    main()
