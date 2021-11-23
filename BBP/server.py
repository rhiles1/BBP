import time
from socket import *
from socket import *
import json
import app.request
import app.response
import app.Helpers
from datetime import datetime

# configurations
server_port = 13037
server_socket = socket(AF_INET, SOCK_STREAM)

# socket init
server_socket.bind(('', server_port))
server_socket.listen(1)

# init DB obj
db = {}
default_messages = {"owner": [], "room": []}
db['default'] = default_messages

try:
    # read in data
    f = open('data.json')
    db = json.load(f)
    print("file read in successfully")
except error:
    print("error reading in file")


# status message
print('The server is ready to receive')

# waiting to accept
connection_socket, addr = server_socket.accept()

status = True
while status:
    # server listening
    requestStr = connection_socket.recv(1024).decode()

    # init message & deserialize request
    request_obj = app.request.Request()
    request_obj.request = json.loads(requestStr)

    # POST controller
    if request_obj.request["method"] == "POST":
        for room in db:
            if room == request_obj.request["body"]["where"]:
                newMessage = request_obj.request["body"]
                newMessage['owner'] = addr
                newMessage['timestamp'] = str(datetime.now())
                db[room]["room"].append(newMessage)

                response = app.response.Response("POST", "all good")
                json_string = json.dumps(response.response)
                connection_socket.send(json_string.encode())

                app.Helpers.JsonSave(db)
                break

    # GET controller
    elif request_obj.request["method"] == "GET":
        for room in db:
            if room == request_obj.request["body"]["where"]:
                body = db[room]["room"]

                response = app.response.Response("GET", body)
                json_string = json.dumps(response.response)
                connection_socket.send(json_string.encode())
                break

    # GETSUBS controller
    elif request_obj.request["method"] == "GETSUBS":
        for room in db:
            if room == request_obj.request["body"]["where"]:
                body = []
                for message in db[room]["room"]:
                    body.append({"where": message["where"], "subject": message["subject"]})

                response = app.response.Response("GET", body)
                json_string = json.dumps(response.response)
                connection_socket.send(json_string.encode())
                break

    # GETBYSUB controller
    elif request_obj.request["method"] == "GETBYSUB":
        for room in db:
            if room == request_obj.request["body"]["where"]:
                body = []
                for message in db[room]["room"]:
                    if message["subject"] == request_obj.request["body"]["subject"]:
                        body.append(message)

                response = app.response.Response("GET", body)
                json_string = json.dumps(response.response)
                connection_socket.send(json_string.encode())
                break

    # GETNEW controller
    elif request_obj.request["method"] == "GETNEW":
        for room in db:
            if room == request_obj.request["body"]["where"]:
                body = []
                for message in db[room]["room"]:
                    if message["timestamp"] > request_obj.request["body"]["timestamp"]:
                        body.append(message)

                if not body:
                    body.append({"subject": "NO NEW MESSAGES", "message": "****"})
                response = app.response.Response("GET", body)
                json_string = json.dumps(response.response)
                connection_socket.send(json_string.encode())
                break

    # CREATE controller
    elif request_obj.request["method"] == "CREATE":
        # check to see if name is available
        for room in db:
            if room == request_obj.request["body"]["name"]:
                response = app.response.Response("CREATE", "room name already exists, try again")
                json_string = json.dumps(response.response)
                connection_socket.send(json_string.encode())
                break

        newRoom = []
        owner = addr
        db[request_obj.request["body"]["name"]] = {"owner": owner, "room": newRoom}

        # response
        response = app.response.Response("CREATE", "all good")
        json_string = json.dumps(response.response)
        connection_socket.send(json_string.encode())

    # EXIT controller
    elif request_obj.request["method"] == "EXIT":
        # save json -- actually I should continously save json
        status = False


connection_socket.close()





# get by subject X
# get by "new" -> timestamp?? -> client saves last timestamp in a global var, the is sent over in request
# get just subject lines -> GETSUB X

# add errors when messages aren't found
# add deletes (going to need to add owner to message)
# add multi-client functionality
# implemnt json save functionality





"""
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
"""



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
