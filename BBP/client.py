from socket import *
import app.request
import app.response
import json


# configurations
serverName = 'localhost'
serverPort = 13037

# socket init
clientSocket = socket(AF_INET, SOCK_STREAM)
clientSocket.connect((serverName, serverPort))

openRequest = app.request.Request("OPEN")
jsonString = json.dumps(openRequest.request)

clientSocket.send(jsonString.encode())

status = True
while status:
    responseString = clientSocket.recv(1024).decode()

    # init meessage
    responseObject = app.response.Response()
    responseObject.response = json.loads(responseString)

    array = []
    for question in responseObject.response["questions"]:
        array.append(input(question + ": "))

    newRequest = app.request.Request("RESPONSE")
    newRequest.request["body"] = array

    jsonString = json.dumps(newRequest.request)
    clientSocket.send(jsonString.encode())


clientSocket.close()


