import sentry_sdk
from sentry_sdk import capture_event
from sentry_sdk.scrubber import EventScrubber

from settings import DSN

def before_send(event, hint):
    print("\n\n", event, "\n\n")
    return event

def test_recursive_event_scrubber():
    sentry_sdk.init(
        dsn=DSN,
        event_scrubber=EventScrubber(recursive=True),
        debug=True,
        before_send=before_send,
    )
    complex_structure = {
        "deep": {
            "deeper": [{"deepest": {"password": "my_darkest_secret"}}],
        },
    }

    capture_event({"extra": complex_structure})

def main():
    test_recursive_event_scrubber()

    sentry_sdk.serializer.MAX_DATABAG_DEPTH = 100
    sentry_sdk.serializer.MAX_DATABAG_BREADTH = 100

    test_recursive_event_scrubber()

if __name__ == '__main__':
    main()
