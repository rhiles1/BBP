import json
from socket import *
import app.request
import app.response
import app.controller


default = {"totalMessage": 0}
db = {"default": default}

PORT = 13037
socket = socket(AF_INET, SOCK_STREAM)
socket.bind(('', PORT))
socket.listen(1)
print('The server is ready to receive')
while True:
    connection, address = socket.accept()
    rawData = connection.recv(1024).decode()

    # init request
    request = app.request.Request()

    # init response
    response = app.response.Response()
    try:
        request.request = json.loads(rawData)

        # controller
        controller = app.controller.Controller()
        controller.route(request, response, db)

        # response
        connection.send(json.dumps(response.response).encode())
        connection.close()

    except json.decoder.JSONDecodeError as error:
        print(error)
        response.response = {"ok": "error"}
        connection.close()




