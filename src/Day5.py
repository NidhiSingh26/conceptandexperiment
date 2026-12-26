import itertools
import json
import sys
import threading
import time
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

votes = 10
vote_lock = threading.Lock()

class LoadBalancerHandler(BaseHTTPRequestHandler):
    def _send_json(self, status_code, payload):
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(payload).encode("utf-8"))

    def do_GET(self):
        if self.path == "":
        
        
            url = f"http://127.0.0.1:{8001}/api/vote"
            req = urllib.request.Request(
                url,
                headers={"Content-Type": "application/json"},
                method="GET"
            )

            with urllib.request.urlopen(req) as response:
                result = json.loads(response.read().decode("utf-8"))
    
        else:
            self._send_json(404, {"error": "Endpoint not found"})

    def do_PUT(self):
        if self.path == "/api/vote":
            content_length = int(self.headers.get("Content-Length", 0))
            raw_body = self.rfile.read(content_length).decode("utf-8")

            try:
                data = json.loads(raw_body) if raw_body else {}
            except json.JSONDecodeError:
                self._send_json(400, {"error": "Invalid JSON"})
                return

            voter_name = data.get("voter_name", "Anonymous")

            global votes
            with vote_lock:
                votes += 1
                updated_votes = votes
                print(f"{voter_name} voted via Server {self.server.server_id} on port {self.server.server_port}")

            self._send_json(200, {
                "message": f"{voter_name} voted via Server {self.server.server_id}",
                "port": self.server.server_port,
                "total_votes": updated_votes
            })
        else:
            self._send_json(404, {"error": "Endpoint not found"})

    def log_message(self, format, *args):
        pass

class ServerHandler(BaseHTTPRequestHandler):
    def _send_json(self, status_code, payload):
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(payload).encode("utf-8"))

    def do_GET(self):
        if self.path == "/api/votes":
            with vote_lock:
                current_votes = votes
            self._send_json(200, {
                "server_id": self.server.server_id,
                "port": self.server.server_port,
                "votes": current_votes
            })
        else:
            self._send_json(404, {"error": "Endpoint not found"})

    def do_PUT(self):
        if self.path == "/api/vote":
            content_length = int(self.headers.get("Content-Length", 0))
            raw_body = self.rfile.read(content_length).decode("utf-8")

            try:
                data = json.loads(raw_body) if raw_body else {}
            except json.JSONDecodeError:
                self._send_json(400, {"error": "Invalid JSON"})
                return

            voter_name = data.get("voter_name", "Anonymous")

            global votes
            with vote_lock:
                votes += 1
                updated_votes = votes
                print(f"{voter_name} voted via Server {self.server.server_id} on port {self.server.server_port}")

            self._send_json(200, {
                "message": f"{voter_name} voted via Server {self.server.server_id}",
                "port": self.server.server_port,
                "total_votes": updated_votes
            })
        else:
            self._send_json(404, {"error": "Endpoint not found"})

    def log_message(self, format, *args):
        pass


class Server:
    def __init__(self, server_id, port):
        self.server_id = server_id
        self.port = port
        self.httpd = ThreadingHTTPServer(("127.0.0.1", port), ServerHandler)
        self.httpd.server_id = server_id

    def start(self):
        thread = threading.Thread(target=self.httpd.serve_forever, daemon=True)
        thread.start()


class LoadBalancer:
    def __init__(self, servers):
        self.server_pool = itertools.cycle(servers)

        self.lb_lock = threading.Lock()      
        self.port = 8000
        self.httpd = ThreadingHTTPServer(("127.0.0.1", self.port), LoadBalancerHandler)

    def route_request(self, voter_name):
        with self.lb_lock:
            target_server = next(self.server_pool)

        url = f"http://127.0.0.1:{target_server.port}/api/vote"
        payload = json.dumps({"voter_name": voter_name}).encode("utf-8")
        req = urllib.request.Request(
            url,
            data=payload,
            headers={"Content-Type": "application/json"},
            method="PUT"
        )

        with urllib.request.urlopen(req) as response:
            result = json.loads(response.read().decode("utf-8"))

        return target_server, result

    def start(self):
        thread = threading.Thread(target=self.httpd.serve_forever, daemon=True)
        thread.start()


if __name__ == "__main__":
    servers = [Server(1, 8001), Server(2, 8002), Server(3, 8003)]
    load_balancer = LoadBalancer(servers)
    load_balancer.start()
    for server in servers:
        server.start()

    print("Servers started. Use the load balancer to route requests.")

    # for i in range(5):
    #     target_server, response_data = load_balancer.route_request(f"Voter-{i+1}")
    #     print(f"Request routed to Server {target_server.server_id} on port {target_server.port}")
    #     time.sleep(1)
    #     print(f"Total votes after this request: {response_data['total_votes']}")

    print("Finished simulating requests.")
    print(f"Final total votes: {votes}")

    print("Finished simulating requests.")
    print(f"Final total votes: {votes}")

    print("\nServers are still listening on ports 8001, 8002, and 8003.")
    print("Press Ctrl+C to shut down.")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nShutting down servers...")
        for server in servers:
            server.httpd.shutdown()
            server.httpd.server_close()
        print("All servers shut down.")
