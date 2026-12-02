import hashlib
import hmac
import json
import threading
import time
from http.server import BaseHTTPRequestHandler, HTTPServer
expected
def test_webhook_queue_overflow_drops_instead_of_blocking(hub):
    n = WebhookNotifier([WebhookConfig(url=hub.url)], max_queue=2)  # worker not started: queue fills
    start = time.time()for d in json.loads(body)]
    edge = [d for d in sent if d["sensor_id"] == "edge-1"]
    assert len(edge) == 120 and all(verify(secret, d) for d in edge)  # signed by the node, verifiable at the hub
    assert "sig" not in next(d for d in sent if d["sensor_id"] == "other")  # no secret => forwarded as is
    assert max(len(json.loads(b)) for _, _, b in hub.requests) <= 50


def test_forwarder_survives_hub_outage_with_bounded_memory_and_recovers():
    f = Forwarder("http://127.0.0.1:9", None, flush_s=0.05, max_queue=100, retries=0, timeout_s=0.5)
    for i in range(1000):  # not started: simulates a long outage
        f.submit({"sensor_id": "e", "t": float(i)})
    assert f.stats["dropped"] == 900 and len(f._q) == 100  # oldest shed, memory capped
    f.start()
    assert wait(lambda: f.stats["failed_batches"] >= 1, 5)
    f.stop(drain_s=0.2)
    good = Hub()
    try:
        g = Forwarder(good.url, None, flush_s=0.05)
        g.start()
        g.submit({"sensor_id": "e", "t": 1.0})
        assert wait(lambda: g.stats["forwarded"] == 1)
        g.stop()
    finally:
        good.close()


def test_forwarder_does_not_retry_auth_errors():
    class Deny(BaseHTTPRequestHandler):
        hits = 0

        def do_POST(self):  # noqa: N802
            Deny.hits += 1
            self.rfile.read(int(self.headers["content-length"]))
            self.send_response(401)
            self.end_headers()

        def log_message(self, *a):
            pass

    srv = HTTPServer(("127.0.0.1", 0), Deny)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        f = Forwarder(f"http://127.0.0.1:{srv.server_port}", "bad-key", flush_s=0.05, retries=4)
        f.start()
        f.submit({"sensor_id": "e", "t": 1.0})
        assert wait(lambda: f.stats["failed_batches"] == 1)
        f.stop()
        assert Deny.hits == 1  # a wrong key cannot succeed on retry: no hammering the hub
    finally:
        srv.shutdown()
