import datetime
import json

class Controller:
    def route(self, request, response, db):
        if request.request.get("method") == "create":
            if request.request["room"] in db.values():
                response.response = {"error": "room already exists"}
                return

            db[request.request["room"]] = {"password": request.request["password"], "totalMessage": 0}
            response.response = {"ok": "room created"}
            return

        elif request.request.get("method") == "post":
            if request.request["room"] not in db.keys():
                response.response = {"error": "room doesn't exist"}
                return
            new_message = {"subject": request.request.get("subject"), "message": request.request.get("message"),
                           "password": request.request.get("password"), "time": str(datetime.datetime.now())}

            db[request.request["room"]][db[request.request["room"]]["totalMessage"]] = new_message
            db[request.request["room"]]["totalMessage"] += 1
            response.response = {"ok": "message posted"}
            return

        elif request.request.get("method") == "get":
            if request.request["room"] not in db.keys():
                response.response = {"error": "room doesn't exist"}
                return
            response.response = db.get(request.request["room"])
            return

        elif request.request.get("method") == "delete":
            if request.request["room"] not in db.keys():
                response.response = {"error": "room doesn't exist"}
                return

            if request.request["password"] != db.get(request.request["room"]).get("password"):
                response.response = {"error": "incorrect password"}
                return

            db.pop(request.request["room"])
            response.response = {"ok": "room deleted"}
            return

        elif request.request.get("method") == "remove":
            if request.request["room"] not in db.keys():
                response.response = {"error": "room doesn't exist"}
                return

            if int(request.request["number"]) not in db.get(request.request["room"]).keys():
                response.response = {"error": "message doesn't exist"}
                return

            if request.request["password"] != db.get(request.request["room"]).get(int(request.request["number"])).get("password"):
                response.response = {"error": "incorrect password"}
                return

            db[request.request["room"]].pop(int(request.request["number"]))
            response.response = {"ok": "message deleted"}
            return

        response.response = {"error": "internal server error"}
        return
