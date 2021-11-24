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
        request.send(client_socket)

        # wait for response
        response_obj = app.response.Response()
        response_obj.receive(client_socket)

        # print
        response_obj.print_string_body()

    elif u_input == "get":
        # gather info
        u_where = input("Where do you want to get?: ")

        # create body
        body = {'where': u_where}

        # new request
        request = app.request.Request("GET", body)
        request.send(client_socket)

        # wait for response
        response_obj = app.response.Response()
        response_obj.receive(client_socket)

        # print
        if response_obj.response["method"] == "ERROR":
            response_obj.print_string_body()
        else:
            response_obj.print_sub_mess()

    elif u_input == "getsub":
        # gather info
        u_where = input("Where do you want to get?: ")

        # create body
        body = {'where': u_where}

        # new request
        request = app.request.Request("GETSUB", body)
        request.send(client_socket)

        # wait for response
        response_obj = app.response.Response()
        response_obj.receive(client_socket)

        # print
        if response_obj.response["method"] == "ERROR":
            response_obj.print_string_body()
        else:
            response_obj.print_sub()
    ## **** LEFT OFF HERE ****
    elif u_input == "getbysub":
        # gather info
        u_where = input("Where do you want to get?: ")
        u_sub = input("What's the subject?: ")

        # create body
        body = {'where': u_where, 'subject': u_sub}

        # new request
        request = app.request.Request("GETSUB", body)
        request.send(client_socket)

        # wait for response
        response_obj = app.response.Response()
        response_obj.receive(client_socket)

        # print
        if response_obj.response["method"] == "ERROR":
            response_obj.print_string_body()
        else:
            response_obj.print_sub_mess()


    elif u_input == "getnew":
        # gather info
        u_where = input("Where do you want to get?: ")

        # create body
        body = {'where': u_where, 'timestamp': str(last_checked)}

        # new request
        request = app.request.Request("GETNEW", body)
        request.send(client_socket)

        # wait for response
        response_obj = app.response.Response()
        response_obj.receive(client_socket)

        last_checked = datetime.now() # todo: need to make this multi-tenant

        # print
        if response_obj.response["method"] == "ERROR":
            response_obj.print_string_body()
        else:
            response_obj.print_sub_mess()

    elif u_input == "create":
        # user sends name, either gets accepted or rejected
        # gather info
        u_where = input("Where do you want to call the room?: ")

        # create body
        body = {'name': u_where}

        # new request
        request = app.request.Request("CREATE", body)
        request.send(client_socket)

        # wait for response
        response_obj = app.response.Response()
        response_obj.receive(client_socket)

        # print
        response_obj.print_string_body()

    elif u_input == "delmess":
        # gather info
        u_where = input("Which room is the message in?: ")
        u_seq_num = input("Which message do you want to delete? (sequence number): ")

        # create body
        body = {'where': u_where, 'seq_num': u_seq_num}

        # new request
        request = app.request.Request("DELETE", body)
        request.send(client_socket)

        # wait for response
        response_obj = app.response.Response()
        response_obj.receive(client_socket)

        # print
        response_obj.print_string_body()

    elif u_input == "delroom":
        # gather info
        u_where = input("Which room are you deleting?: ")

        # create body
        body = {'where': u_where}

        # new request
        request = app.request.Request("DELROOM", body)
        request.send(client_socket)

        # wait for response
        response_obj = app.response.Response()
        response_obj.receive(client_socket)

        # print
        response_obj.print_string_body()

    elif u_input == "exit":
        # new request
        request = app.request.Request("EXIT")
        request.send(client_socket)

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


