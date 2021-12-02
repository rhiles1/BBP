import time
from socket import *
import json
import app.request
from datetime import datetime


status = True
getNew = {}

while status:
    u_input = input('What do you want to do?: ')

    request = app.request.Request()
    u_room = ""
    u_sub = ""
    if u_input == 'get':
        u_room = input('Get from what room?: ')
        request.body["method"] = "get"
        request.body["room"] = u_room

    elif u_input == 'get only subs':
        u_room = input('Get from what room?: ')
        request.body["method"] = "get"
        request.body["room"] = u_room

    elif u_input == 'get by sub':
        u_room = input('Get from what room?: ')
        u_sub = input('Get what subject?: ')
        request.body["method"] = "get"
        request.body["room"] = u_room

    elif u_input == 'get new':
        u_room = input('Get from what room?: ')
        request.body["method"] = "get"
        request.body["room"] = u_room

    elif u_input == 'create':
        u_room = input('What is the name of the new room?: ')
        u_password = input('What is the password of the new room?: ')

        request.body["method"] = "create"
        request.body["room"] = u_room
        request.body["password"] = u_password

    elif u_input == 'post':
        u_room = input('What is the name of the room?: ')
        u_sub = input('What is the subject of the message?: ')
        u_message = input('What is the body of the message?: ')
        u_password = input('What is the password of the message?: ')

        request.body["method"] = "post"
        request.body["room"] = u_room
        request.body["subject"] = u_sub
        request.body["message"] = u_message
        request.body["password"] = u_password

    elif u_input == 'remove':
        u_room = input('What is the name of the room?: ')
        u_number = input('What is the number of the message?: ')
        u_password = input('What is the password of the message?: ')

        request.body["method"] = "remove"
        request.body["room"] = u_room
        request.body["number"] = u_number
        request.body["password"] = u_password

    elif u_input == 'delete':
        u_room = input('What is the name of the room?: ')
        u_password = input('What is the password of the message?: ')

        request.body["method"] = "delete"
        request.body["room"] = u_room
        request.body["password"] = u_password

    elif u_input == 'quit':
        status = False

    elif u_input == "help":
        print("Options are: ")
        print("Options are: ")


    else:
        print("Input not understood... type help for help")


    serverName = 'localhost'
    serverPort = 13037
    clientSocket = socket(AF_INET, SOCK_STREAM)
    clientSocket.connect((serverName, serverPort))
    clientSocket.send(json.dumps(request.body).encode())

    response = clientSocket.recv(1024)
    response = response.decode()

    if u_input == "get":
        response = json.loads(response)
        try:
            print(response["error"])
        except KeyError:
            response.pop("password", "")
            response.pop("totalMessage", "")

            if getNew.get(u_room, "") == "":
                getNew[u_room] = datetime.min

            for message in response.values():
                print("subject: " + message["subject"])
                print("message: " + message["message"])
            getNew[u_room] = datetime.now()

    elif u_input == "get only subs":
        response = json.loads(response)
        try:
            print(response["error"])
        except KeyError:
            response.pop("password", "")
            response.pop("totalMessage", "")
            for message in response.values():
                print("subject: " + message["subject"])

    elif u_input == "get by sub":
        response = json.loads(response)
        try:
            print(response["error"])
        except KeyError:
            response.pop("password", "")
            response.pop("totalMessage", "")
            for message in response.values():
                if message["subject"] == u_sub:
                    print("subject: " + message["subject"])
                    print("message: " + message["message"])

    elif u_input == "get new":
        response = json.loads(response)
        try:
            print(response["error"])
        except KeyError:
            response.pop("password", "")
            response.pop("totalMessage", "")

            if getNew.get(u_room, "") == "":
                getNew[u_room] = datetime.min

            for message in response.values():
                if datetime.strptime(message["time"], '%Y-%m-%d %H:%M:%S.%f') > getNew[u_room]:
                    print("subject: " + message["subject"])
                    print("message: " + message["message"])

            getNew[u_room] = datetime.now()

    else:
        response = json.loads(response)
        try:
            print(response["ok"])
        except KeyError:
            print(response["error"])

    print('From Server: ', response)
    clientSocket.close()