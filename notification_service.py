"""
Notification Microservice:
This microservice receives notifications over HTTP and stores them.
POST /notify
    Adds a notification.
GET /notifications
    Returns all stored notification.
DELETE /notifications
    Clears all stored notifications.

To run the microservice, open a terminal in this folder and execute: python notification_service.py
The service will run on http://localhost:3000
"""
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import os

notifications = []


class NotificationHandler(BaseHTTPRequestHandler):

    def _send_json(self, code, data):
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data, indent=4).encode())

    def do_POST(self):

        if self.path != "/notify":
            self._send_json(404, {"error": "Endpoint not found"})
            return

        length = int(self.headers["Content-Length"])
        body = self.rfile.read(length)

        try:
            notification = json.loads(body.decode())

            required = [
                "notificationID",
                "sender",
                "message"
            ]

            for field in required:
                if field not in notification:
                    raise ValueError(f"Missing '{field}'")

            notifications.append(notification)

            with open("notifications.json", "w") as file:
                json.dump(notifications, file, indent=4)

            self._send_json(
                200,
                {
                    "status": "success",
                    "notification": notification
                }
            )

        except Exception as e:
            self._send_json(
                400,
                {
                    "status": "error",
                    "message": str(e)
                }
            )

    def do_GET(self):

        if self.path != "/notifications":
            self._send_json(404, {"error": "Endpoint not found"})
            return

        self._send_json(200, notifications)

    def do_DELETE(self):

        if self.path != "/notifications":
            self._send_json(404, {"error": "Endpoint not found"})
            return

        notifications.clear()

        with open("notifications.json", "w") as file:
            json.dump(notifications, file, indent=4)

        self._send_json(
            200,
            {
                "status": "success",
                "message": "All notifications deleted"
            }
        )

def run():

    if os.path.exists("notifications.json"):
        with open("notifications.json") as file:
            try:
                notifications.extend(json.load(file))
            except:
                pass

    server = HTTPServer(("localhost", 3000), NotificationHandler)

    print("Notification Microservice Running")
    print("http://localhost:3000")

    server.serve_forever()

if __name__ == "__main__":
    run()