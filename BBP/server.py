from socket import *
import threading
import app.request
import app.response
from datetime import datetime

# configurations
server_port = 13037
server_socket = socket(AF_INET, SOCK_STREAM)

# bind
try:
    server_socket.bind(('', server_port))
except error as e:
    print(str(e))

# status message
print('The server is ready to receive')
server_socket.listen(1)

# init DB obj
db = {}

# init DB obj
default_messages = {"owner": [], "room": [], "size": 0}
db['default'] = default_messages


while(True):
    # waiting to accept
    connection_socket, addr = server_socket.accept()
    threading.Thread().start()

    # server listening, init message, & deserialize request
    request_obj = app.request.Request()
    request_obj.receive(connection_socket)

    # POST controller
    if request_obj.request["method"] == "POST":
        for room in db:
            if room == request_obj.request["body"]["where"]:
                # created new message
                newMessage = request_obj.request["body"]
                newMessage['owner'] = addr
                newMessage['timestamp'] = str(datetime.now())
                db[room]["size"] += 1 # incrementing seq_num
                newMessage['seq_num'] = db[room]["size"]

                # add message to room
                db[room]["room"].append(newMessage)

                # sending receipt
                app.response.Response("OK", "Message posted").send(connection_socket)
                break

        # room not found
        app.response.Response("ERROR", "ERROR: Couldn't find room").send(connection_socket)

    # GET controller
    elif request_obj.request["method"] == "GET":
        body = []
        for room in db:  # find room
            if room == request_obj.request["body"]["where"]: # match
                body = db[room]["room"]  # building response body
                app.response.Response("OK", body).send(connection_socket)  # send receipt
                break

        if not body:  # case where room isn't found
            app.response.Response("ERROR", "Couldn't find room").send(connection_socket)

    # GETSUB controller
    elif request_obj.request["method"] == "GETSUB":
        body = []
        for room in db:
            if room == request_obj.request["body"]["where"]:
                for message in db[room]["room"]:
                    body.append({"where": message["where"], "subject": message["subject"]})

                app.response.Response("OK", body).send(connection_socket)
                break

        if not body:  # case where room isn't found
            app.response.Response("ERROR", "Couldn't find room").send(connection_socket)

    # GETBYSUB controller
    elif request_obj.request["method"] == "GETBYSUB":
        body = []
        for room in db:
            if room == request_obj.request["body"]["where"]:
                for message in db[room]["room"]:
                    if message["subject"] == request_obj.request["body"]["subject"]:
                        body.append(message)

                app.response.Response("OK", body).send(connection_socket)
                break

        if not body:  # case where room isn't found
            app.response.Response("ERROR", "Couldn't find room").send(connection_socket)

    # GETNEW controller
    elif request_obj.request["method"] == "GETNEW":
        body = []
        for room in db:
            if room == request_obj.request["body"]["where"]:
                for message in db[room]["room"]:
                    if message["timestamp"] > request_obj.request["body"]["timestamp"]:
                        body.append(message)

                if not body:
                    app.response.Response("ERROR", "No new messages!").send(connection_socket)
                else:
                    app.response.Response("OK", body).send(connection_socket)
                break

        if not body:
            app.response.Response("ERROR", "Couldn't find room").send(connection_socket)

    # CREATE controller
    elif request_obj.request["method"] == "CREATE":
        # check to see if name is available
        available = True
        for room in db:
            if room == request_obj.request["body"]["name"]:
                app.response.Response("ERROR", "Room name already exists").send(connection_socket)
                available = False
                break

        if available:
            newRoom = []
            owner = addr
            db[request_obj.request["body"]["name"]] = {"owner": owner, "room": newRoom, "size": 0}

            # response
            app.response.Response("OK", "Room created").send(connection_socket)

    # DELETE controller
    elif request_obj.request["method"] == "DELETE":
        body = []
        for room in db:
            if room == request_obj.request["body"]["where"]:
                for message in db[room]["room"]:
                    if message["seq_num"] == int(request_obj.request["body"]["seq_num"]):
                        if message["owner"] == addr:
                            db[room]["room"].remove(message)
                            body = "Deleted message"
                            break
                        else:
                            body = "You don't have permission to delete this"
                            break
                if not body:
                    body = "COULDN'T FIND MESSAGE"
                break

        if not body:
            app.response.Response("ERROR", "Couldn't find room").send(connection_socket)
        else:
            app.response.Response("OK", body).send(connection_socket)

    # DELETEROOM controller
    elif request_obj.request["method"] == "DELROOM":
        body = []
        for room in db:
            if room == request_obj.request["body"]["where"]:
                if db[room]["owner"] == addr:
                    del db[room]
                    app.response.Response("OK", "Deleted room").send(connection_socket)
                    break
                else:
                    body = "You don't have permission to delete this"
                    break
            body = "Couldn't find room"

        app.response.Response("ERROR", body).send(connection_socket)

    # EXIT controller
    elif request_obj.request["method"] == "EXIT":
        status = False
