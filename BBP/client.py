from socket import *
import json
import app.request
from datetime import datetime


status = True
getNew = {}
print("The public bulletin board is called 'default'")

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

    elif u_input == 'exit':
        status = False

    elif u_input == "help":
        print("Options are: ")
        print("get: to get all messages from a room")
        print("get only subs: to get only the subjects from a room")
        print("get by sub: to get a message from a room by a subject")
        print("get new: to get only new messages from a room")
        print("create: to create a new room")
        print("post: to add a message to a room")
        print("remove: to delete a message")
        print("delete: to delete a room")
        print("exit: to exit")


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

            for message in response.items():
                print("number: " + message[0])
                print("subject: " + message[1]["subject"])
                print("message: " + message[1]["message"])
                print("")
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
                print("")

    elif u_input == "get by sub":
        response = json.loads(response)
        try:
            print(response["error"])
        except KeyError:
            response.pop("password", "")
            response.pop("totalMessage", "")
            for message in response.items():
                if message[1]["subject"] == u_sub:
                    print("number: " + message[0])
                    print("subject: " + message[1]["subject"])
                    print("message: " + message[1]["message"])
                    print("")

    elif u_input == "get new":
        response = json.loads(response)
        try:
            print(response["error"])
        except KeyError:
            response.pop("password", "")
            response.pop("totalMessage", "")

            if getNew.get(u_room, "") == "":
                getNew[u_room] = datetime.min

            for message in response.items():
                if datetime.strptime(message[1]["time"], '%Y-%m-%d %H:%M:%S.%f') > getNew[u_room]:
                    print("number: " + message[0])
                    print("subject: " + message[1]["subject"])
                    print("message: " + message[1]["message"])
                    print("")

            getNew[u_room] = datetime.now()

    else:
        response = json.loads(response)
        try:
            print(response["ok"])
        except KeyError:
            print(response["error"])

    # print('From Server: ', response) # used for debugging
    clientSocket.close()
