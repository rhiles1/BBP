import json
from socket import *
import app.request
import app.response
import app.controller
from _thread import *


def JsonSave(data):
    try:
        with open('data.json', 'w') as outfile:
            json.dump(data, outfile, indent=4)
    except error as e:
        print(e)


def threaded_client(args):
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

    # JsonSave(db) # commented out for submission


default = {"totalMessage": 0}
db = {"default": default}

""" 
# data saver that has been commented out for submission
u_load = input("Hello server admin... do you want to load data from disk?: ('y' or 'n')")
if u_load == "y":
    try:
        f = open('data.json')
        db = json.load(f)
        print("file read in successfully")
    except FileNotFoundError:
        print("file not found... making one for you")
        JsonSave(db)
"""

PORT = 13037
socket = socket(AF_INET, SOCK_STREAM)
socket.bind(('', PORT))
socket.listen(1)
print('The server is ready to receive')

while True:
    connection, address = socket.accept()

    # start new thread
    start_new_thread(threaded_client, (connection, ))
