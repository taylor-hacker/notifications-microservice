"""
This is a demo script for the Notification Microservice. 
It demonstrates how to send notifications, retrieve stored notifications, and clear all notifications. 
To run the demo, open a terminal in this folder and execute: python notification_service.py
Then in a separate terminal, run: python demo.py
It will send a series of 5 notifications, display the stored notifications, and then clear them.
"""

import json
import urllib.request


BASE_URL = "http://localhost:3000"


def send_notification(notificationID, sender, message):

    notification = {
        "notificationID": notificationID,
        "sender": sender,
        "message": message
    }

    request = urllib.request.Request(
        BASE_URL + "/notify",
        data=json.dumps(notification).encode(),
        headers={
            "Content-Type": "application/json"
        },
        method="POST"
    )

    with urllib.request.urlopen(request) as response:
        return json.loads(response.read().decode())


def get_notifications():

    with urllib.request.urlopen(
        BASE_URL + "/notifications"
    ) as response:

        return json.loads(response.read().decode())

def delete_notifications():

    request = urllib.request.Request(
        BASE_URL + "/notifications",
        method="DELETE"
    )

    with urllib.request.urlopen(request) as response:
        return json.loads(response.read().decode())

def run_demo():

    print("\nDEMO TESTS\n")

    tests = [

        (1,
         "Inventory Service",
         "Item 42 is low in stock."),

        (2,
         "Order Service",
         "Order #1045 has shipped."),

        (3,
         "Account Service",
         "Password changed successfully."),

        (4,
         "System Monitor",
         "CPU usage exceeded 90%."),

        (5,
         "Admin",
         "Maintenance starts at 10 PM.")
    ]

    print("Running POST Tests:\n")

    for test in tests:

        response = send_notification(*test)

        print(response)
        print()

    print("\nRunning GET Test:\n")

    notifications = get_notifications()

    for notification in notifications:
        print(notification)

    print("Clearing Notifications:\n")

    response = delete_notifications()

    print(response)

if __name__ == "__main__":
    run_demo()