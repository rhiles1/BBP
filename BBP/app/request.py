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
