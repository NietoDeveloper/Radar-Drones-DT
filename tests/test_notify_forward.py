import hashlib
import hmac
import json
import threading
import time
from http.server import BaseHTTPRequestHandler, HTTPServer
expected
def test_webhook_queue_overflow_dropers["content-length"]))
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
