from socket import *
from socket import *
import json
import app.request
import app.response

# configurations
serverPort = 13037
serverSocket = socket(AF_INET,SOCK_STREAM)

# socket init
serverSocket.bind(('', serverPort))
serverSocket.listen(1)
connectionSocket, addr = serverSocket.accept()

print('The server is ready to receive')

status = True
while status:
    requestString = connectionSocket.recv(1024).decode()

    # init message
    requestObject = app.request.Request()
    requestObject.request = json.loads(requestString)

    if requestObject.request["method"] == "OPEN":
        welcomeString = "Welcome to the bulletin board.  What do you want to do?  (type 'help' for list of options)"
        welcomeInputs = [welcomeString]

        welcomeResponse = app.response.Response("OPEN", welcomeInputs)
        jsonString = json.dumps(welcomeResponse.response)
        connectionSocket.send(jsonString.encode())

    elif requestObject.request["method"] == "RESPONSE":
        if requestObject.request["body"][0] == "POST":
            string = "Input subject"
            string2 = "Input body"
            welcomeInputs = [string, string2]

            response = app.response.Response("RESPONSE", welcomeInputs)
            jsonString = json.dumps(response.response)
            connectionSocket.send(jsonString.encode())
        else:
            for x in requestObject.request["body"]:
                print(x)
            requestObject.request["method"] = "OPEN"













    # todo: https://www.geeksforgeeks.org/python-import-module-outside-directory/ third method to create package
    # todo: create classes in packages (message, bulleton, user??)
    # todo: paramaterize startup

"""
response = connectionSocket.recv(1024).decode()

# init message
message_object = app.request.Request()

# convert response to py object
message_object.decode(response)
if response.type == "post":
    input1 = "Input subject"
    input2 = "Input body"
    inputs = [message1, message2]
    request = Message("", "", "", inputs)
    connectionSocket.send(request.encode())

print(message_object.subject)
print(message_object.body)
"""
