from socket import *
import json
import app.request


status = True
while status:
    u_input = input('What do you want to do?: ')

    serverName = 'localhost'
    serverPort = 12000
    clientSocket = socket(AF_INET, SOCK_STREAM)
    clientSocket.connect((serverName, serverPort))

    request = app.request.Request()
    if u_input == 'get':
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

    elif u_input == 'quit':
        status = False

    else:
        print("Input not understood... type help for help")

    clientSocket.send(json.dumps(request.body).encode())
    modifiedSentence = clientSocket.recv(1024)
    print('From Server: ', modifiedSentence.decode())
    clientSocket.close()