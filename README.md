# notifications-microservice
The Notification Microservice allows applications to create, receive, and delete notifications.
It uses HTTP requests to send and receive notifications between applications.

Each notification contains the following parameters:
- `notificationID` - A unique identifier for the notification.
- `sender` - The application or user sending the notification.
- `message` - The content of the notification.

The service supports the following HTTP operations:

| HTTP Method | Endpoint | Description |
|-------------|----------|-------------|
| POST | `/notify` | Create a new notification |
| GET | `/notifications` | Retrieve all notifications |
| DELETE | `/notifications` | Delete all notifications |

# To use the microservice (request or receive data):

# Example:
The current implementation only supports local host.
Implementing this on a hosted platform would require changing the server configuration and deployment process.
Download or clone the repository.

Start the microservice:

```bash
python notification_service.py
```

The server will start at:

```
http://127.0.0.1:8000
```
# Sending Notification Data

In your code base, you would send a notification using an HTTP POST request.

Example:

```python
notification = {
    "notificationID": 101,
    "sender": "Inventory Service",
    "message": "Item 42 is low in stock."
}


response = urllib.request.Request(
    "http://127.0.0.1:8000/notify",
    data=json.dumps(notification).encode(),
    headers={
        "Content-Type": "application/json"
    },
    method="POST"
)


result = urllib.request.urlopen(response)
```
## Sample Response from POST /notify

```json
{
  "status": "success",
  "notification": {
    "notificationID": 101,
    "sender": "Inventory Service",
    "message": "Item 42 is low in stock."
  }
}
```

# Receiving Notification Data

To retrieve notifications stored by the microservice, another application can send a GET request.

Example:

```python
response = urllib.request.urlopen(
    "http://127.0.0.1:8000/notifications"
)


notifications = json.loads(
    response.read().decode()
)
```

This returns all notifications currently stored by the microservice.

## Sample Response from GET /notifications

```json
[
  {
    "notificationID": 101,
    "sender": "Inventory Service",
    "message": "Item 42 is low in stock."
  },
  {
    "notificationID": 102,
    "sender": "Order Service",
    "message": "Order has shipped."
  }
]
```

# Deleting Notification Data

The microservice also supports deleting stored notifications.

Example:

```python
request = urllib.request.Request(
    "http://127.0.0.1:8000/notifications",
    method="DELETE"
)


response = urllib.request.urlopen(request)
```

## Sample Response from DELETE /notifications

```json
{
  "status": "success",
  "message": "All notifications deleted"
}
```

This removes all notifications currently stored by the service.

# Demo

`demo.py` is a simple test program for the notification microservice.

Run the server first:

```bash
python notification_service.py
```

Then, in a second terminal instance, run:

```bash
python demo.py
```

The demo program tests every function of the microservice using sample notification data.

## UML:
<img width="552" height="550" alt="image" src="https://github.com/user-attachments/assets/dca4b763-6819-498f-a717-d4fb9e77d90f" />
