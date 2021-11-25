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

    
class Request:
    def __init__(self, method=None, body=None):
        self.request = {
            "method": method,
            "body": body
        }

    def send(self, socket):
        json_string = json.dumps(self.request)
        socket.send(json_string.encode())

    def receive(self, socket):
        string = socket.recv(1024).decode()

        self.request = json.loads(string)
