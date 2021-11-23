import array
import enum
import json
from collections import namedtuple
import jsonpickle
from json import JSONEncoder


class Body:
    def __innit__(self, subject=None, message=None):
        self.body = {
            "subject": subject,
            "message": message
        }


class Response:
    def __init__(self, method=None, questions=None):
        self.response = {
            "method": method,
            "body": questions
        }
