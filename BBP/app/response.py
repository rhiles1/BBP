import array
import enum
import json
from collections import namedtuple
import jsonpickle
from json import JSONEncoder


class Body:
    def __init__(self, subject=None, message=None):
        self.body = {
            "subject": subject,
            "message": message
        }


class Response:
    def __init__(self, method=None, body=None):
        self.response = {
            "method": method,
            "body": body
        }

    def print_string_body(self):
        print(self.response["body"])

    def print_sub_mess(self):
        for message in self.response["body"]:
            print("subject: " + message["subject"])
            print("message:  " + message["message"])
            print("")

    def print_sub(self):
        for message in self.response["body"]:
            print("subject: " + message["subject"])
            print("")

    def send(self, socket):
        json_string = json.dumps(self.response)
        socket.send(json_string.encode())

    def receive(self, client_socket):
        response_string = client_socket.recv(1024).decode()

        self.response = json.loads(response_string)
