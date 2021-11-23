import time
from json import JSONDecodeError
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

try:
    # read in data
    f = open('data.json')
    db = json.load(f)
    #print("file read in successfully")
except JSONDecodeError:
    print("error reading in file")

    # init DB obj
    default_messages = {"owner": [], "room": [], "size": 0}
    db['default'] = default_messages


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

                db[room]["size"] += 1
                newMessage['seq_num'] = db[room]["size"]
                db[room]["room"].append(newMessage)

                response = app.response.Response("POST", "all good")
                json_string = json.dumps(response.response)
                connection_socket.send(json_string.encode())

                app.Helpers.JsonSave(db)
                break

        response = app.response.Response("POST", "couldn't find room")
        json_string = json.dumps(response.response)
        connection_socket.send(json_string.encode())

    # GET controller
    elif request_obj.request["method"] == "GET":
        for room in db:
            if room == request_obj.request["body"]["where"]:
                body = db[room]["room"]

                response = app.response.Response("GET", body)
                json_string = json.dumps(response.response)
                connection_socket.send(json_string.encode())
                break

        # response = app.response.Response("GET", "couldn't find room")
        # json_string = json.dumps(response.response)
        # connection_socket.send(json_string.encode())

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

        response = app.response.Response("GETSUBS", [{"subject": "couldn't find room"}])
        json_string = json.dumps(response.response)
        connection_socket.send(json_string.encode())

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

        response = app.response.Response("GETBYSUB", [{"subject": "COULDN'T FIND ROOM", "message": ""}])
        json_string = json.dumps(response.response)
        connection_socket.send(json_string.encode())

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

        response = app.response.Response("GETNEW", "couldn't find room")
        json_string = json.dumps(response.response)
        connection_socket.send(json_string.encode())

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
        db[request_obj.request["body"]["name"]] = {"owner": owner, "room": newRoom, "size": 0}

        # response
        response = app.response.Response("CREATE", "all good")
        json_string = json.dumps(response.response)
        connection_socket.send(json_string.encode())
        app.Helpers.JsonSave(db)

    # DELETE controller
    elif request_obj.request["method"] == "DELETE":
        for room in db:
            if room == request_obj.request["body"]["where"]:
                body = []
                for message in db[room]["room"]:
                    if message["seq_num"] == int(request_obj.request["body"]["seq_num"]):
                        if message["owner"] == addr:
                            db[room]["room"].remove(message)
                            body = "Deleted message"
                            break
                        else:
                            body = "You don't have permission to delete this"

                if not body:
                    body = "COULDN'T FIND MESSAGE"

                # save DB
                app.Helpers.JsonSave(db)
                break
            body = "COULDN'T FIND ROOM"

        response = app.response.Response("DELETE", body)
        json_string = json.dumps(response.response)
        connection_socket.send(json_string.encode())

    # DELETEROOM controller
    elif request_obj.request["method"] == "DELROOM":
        body = []
        for room in db:
            if room == request_obj.request["body"]["where"]:
                if db[room]["owner"] == addr:
                    del db[room]
                    body = "Deleted room"
                    response = app.response.Response("DELETE", body)
                    json_string = json.dumps(response.response)
                    connection_socket.send(json_string.encode())

                    app.Helpers.JsonSave(db)
                    break
                else:
                    body = "You don't have permission to delete this"
                    break
            body = "Couldn't find room"

        response = app.response.Response("GETNEW", body)
        json_string = json.dumps(response.response)
        connection_socket.send(json_string.encode())

    # EXIT controller
    elif request_obj.request["method"] == "EXIT":
        # save json -- actually I should continuously save json
        status = False


connection_socket.close()

# multi-client
# more graceful errors -> error attribute to response



# delete bulleton

# check owner on delete X
# add error when message isn't found
# add multi-client functionality


# get by subject X
# get by "new" -> timestamp?? -> client saves last timestamp in a global var,
# the is sent over in request
# get just subject lines -> GETSUB X

# add errors when messages aren't found **
# add deletes (going to need to add owner to message) (need to check owner)


# implement json save functionality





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
