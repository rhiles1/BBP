import array
import json


class Message:
    def __init__(self, subject, body):
        self.subject = subject
        self.body = body

    def encode(self):
        py_object = {"subject": self.subject, "body": self.body}

        return json.dumps(py_object).encode()

    def decode(self, raw_response):
        json_obj = json.loads(raw_response)
        self.subject = json_obj['subject']
        self.body = json_obj['body']
