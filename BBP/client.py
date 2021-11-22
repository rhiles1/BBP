from socket import *
import app.message
import json


# configurations
serverName = 'localhost'
serverPort = 13037

# socket init
clientSocket = socket(AF_INET, SOCK_STREAM)
clientSocket.connect((serverName, serverPort))

while True:
    serverMessage = clientSocket.recv(1024)
    print('From Server: ', serverMessage.decode())

    subject = input('Input subject: ')
    body = input('Input body: ')
    message = app.message.Message(subject, body)

    clientSocket.send(message.encode())


clientSocket.close()