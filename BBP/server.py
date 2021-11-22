from socket import *
from socket import *
import json
import app.message

# configurations
serverPort = 13037
serverSocket = socket(AF_INET,SOCK_STREAM)

# socket init
serverSocket.bind(('', serverPort))
serverSocket.listen(1)
print('The server is ready to receive')

while True:
    connectionSocket, addr = serverSocket.accept()

    while True:
        welcomeString = "Welcome to the bulletin board.  What do you want to do?  (type 'help' for list of options)"
        connectionSocket.send(welcomeString.encode())

        # raw_response = connectionSocket.recv(1024).decode()
        # json_obj = json.loads(raw_response)
        # message_object = app.message.Message(json_obj['subject'], json_obj['body'])

        response = connectionSocket.recv(1024).decode()

        # init message
        message_object = app.message.Message("", "")

        # convert response to py object
        message_object.decode(response)

        print(message_object.subject)
        print(message_object.body)


    connectionSocket.close()


    # todo: https://www.geeksforgeeks.org/python-import-module-outside-directory/ third method to create package
    # todo: create classes in packages (message, bulleton, user??)
    # todo: paramaterize startup
