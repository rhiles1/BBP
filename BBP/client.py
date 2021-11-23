from socket import *
import app.request
import app.response
import json
from datetime import datetime


# configurations
server_name = 'localhost'
server_port = 13037

# socket init
client_socket = socket(AF_INET, SOCK_STREAM)
client_socket.connect((server_name, server_port))

# global vars
last_checked = datetime.min

status = True
while status:
    # asks user what they want to do
    u_input = input("What would you like to do?: ")

    if u_input == "help":
        print("type 'post' to send a message")
        print("type 'delete' to delete a message")

    elif u_input == "post":
        # gather info
        u_where = input("Where do you want to post?: ")
        u_sub = input("What's the subject?: ")
        u_message = input("What's the message?: ")

        # create body
        body = {'where': u_where, 'subject': u_sub, 'message': u_message}

        # new request
        request = app.request.Request("POST", body)
        json_string = json.dumps(request.request)
        client_socket.send(json_string.encode())

        # wait for response
        response_string = client_socket.recv(1024).decode()
        response_obj = app.response.Response()
        response_obj.response = json.loads(response_string)

        # print
        print(response_obj.response["body"])

    elif u_input == "get":
        # gather info
        u_where = input("Where do you want to get?: ")

        # create body
        body = {'where': u_where}

        # new request
        request = app.request.Request("GET", body)
        json_string = json.dumps(request.request)
        client_socket.send(json_string.encode())

        # wait for response
        response_string = client_socket.recv(1024).decode()
        response_obj = app.response.Response()
        response_obj.response = json.loads(response_string)

        # print
        for message in response_obj.response["body"]:
            print("subject: " + message["subject"])
            print("message:  " + message["message"])
            print("")

    elif u_input == "getsubs":
        # gather info
        u_where = input("Where do you want to get?: ")

        # create body
        body = {'where': u_where}

        # new request
        request = app.request.Request("GETSUBS", body)
        json_string = json.dumps(request.request)
        client_socket.send(json_string.encode())

        # wait for response
        response_string = client_socket.recv(1024).decode()
        response_obj = app.response.Response()
        response_obj.response = json.loads(response_string)

        # print
        for message in response_obj.response["body"]:
            print("subject: " + message["subject"])
            print("")

    elif u_input == "getbysub":
        # gather info
        u_where = input("Where do you want to get?: ")
        u_sub = input("What's the subject?: ")

        # create body
        body = {'where': u_where, 'subject': u_sub}

        # new request
        request = app.request.Request("GETBYSUB", body)
        json_string = json.dumps(request.request)
        client_socket.send(json_string.encode())

        # wait for response
        response_string = client_socket.recv(1024).decode()
        response_obj = app.response.Response()
        response_obj.response = json.loads(response_string)

        # print
        for message in response_obj.response["body"]:
            print("subject: " + message["subject"])
            print("message:  " + message["message"])
            print("")

    elif u_input == "getnew":
        # gather info
        u_where = input("Where do you want to get?: ")

        # create body
        body = {'where': u_where, 'timestamp': str(last_checked)}

        # new request
        request = app.request.Request("GETNEW", body)
        json_string = json.dumps(request.request)
        client_socket.send(json_string.encode())

        # wait for response
        response_string = client_socket.recv(1024).decode()
        response_obj = app.response.Response()
        response_obj.response = json.loads(response_string)

        last_checked = datetime.now()

        # print
        for message in response_obj.response["body"]:
            print("subject: " + message["subject"])
            print("message:  " + message["message"])
            print("")

    elif u_input == "create":
        # user sends name, either gets accepted or rejected

        # gather info
        u_where = input("Where do you want to call the room?: ")

        # create body
        body = {'name': u_where}

        # new request
        request = app.request.Request("CREATE", body)
        json_string = json.dumps(request.request)
        client_socket.send(json_string.encode())

        # wait for response
        response_string = client_socket.recv(1024).decode()
        response_obj = app.response.Response()
        response_obj.response = json.loads(response_string)

        # print
        print(response_obj.response["body"])

    elif u_input == "delmess":
        # gather info
        u_where = input("Which room is the message in?: ")
        u_seq_num = input("Which message do you want to delete? (sequence number): ")

        # create body
        body = {'where': u_where, 'seq_num': u_seq_num}

        # new request
        request = app.request.Request("DELETE", body)
        json_string = json.dumps(request.request)
        client_socket.send(json_string.encode())

        # wait for response
        response_string = client_socket.recv(1024).decode()
        response_obj = app.response.Response()
        response_obj.response = json.loads(response_string)


        # print
        print(response_obj.response["body"])

    elif u_input == "delroom":
        # gather info
        u_where = input("Which room are you deleting?: ")

        # create body
        body = {'where': u_where}

        # new request
        request = app.request.Request("DELROOM", body)
        json_string = json.dumps(request.request)
        client_socket.send(json_string.encode())

        # wait for response
        response_string = client_socket.recv(1024).decode()
        response_obj = app.response.Response()
        response_obj.response = json.loads(response_string)

        # print
        print(response_obj.response["body"])

    elif u_input == "exit":
        # create body

        # new request
        request = app.request.Request("EXIT")
        json_string = json.dumps(request.request)
        client_socket.send(json_string.encode())

        status = False


client_socket.close()









"""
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
"""


