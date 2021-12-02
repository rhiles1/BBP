import array
import enum
import json
from collections import namedtuple
import jsonpickle
from json import JSONEncoder

class Request:
    def __init__(self, method=None, subject=None, message=None, room=None, password=None, number=None):
        self.body = {
            "method": method,
            "room": room,
            "subject": subject,
            "message": message,
            "password": password,
            "number": number
        }

    def send(self, socket):
        json_string = json.dumps(self.request)
        socket.send(json_string.encode())

    def receive(self, socket):
        string = socket.recv(1024).decode()

        self.request = json.loads(string)
