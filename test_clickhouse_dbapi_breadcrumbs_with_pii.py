import sentry_sdk
from sentry_sdk import capture_message
from sentry_sdk.integrations.clickhouse_driver import ClickhouseDriverIntegration

from clickhouse_driver import connect

from settings import DSN

def before_send(event, hint):
    print("\n\n", event, "\n\n")
    return event

def test_clickhouse_dpapi_breadcrumbs_with_pii():
    sentry_sdk.init(
        dsn=DSN,
        integrations=[ClickhouseDriverIntegration()],
        send_default_pii=True,
        debug=True,
        before_send=before_send,
    )

    conn = connect("clickhouse://clickhouse")
    cursor = conn.cursor()
    cursor.execute("DROP TABLE IF EXISTS test")
    cursor.execute("CREATE TABLE test (x Int32) ENGINE = Memory")
    cursor.executemany("INSERT INTO test (x) VALUES", [{"x": 100}])
    cursor.executemany("INSERT INTO test (x) VALUES", [[170], [200]])
    cursor.execute("SELECT sum(x) FROM test WHERE x > %(minv)i", {"minv": 150})
    res = cursor.fetchall()

    assert res[0][0] == 370

    capture_message("hi")


def main():
    test_clickhouse_dpapi_breadcrumbs_with_pii()

    sentry_sdk.serializer.MAX_DATABAG_DEPTH = 100
    sentry_sdk.serializer.MAX_DATABAG_BREADTH = 100

    test_clickhouse_dpapi_breadcrumbs_with_pii()

if __name__ == '__main__':
    main()
