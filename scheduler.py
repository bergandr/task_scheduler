# generate checksums
import zmq
from functions import set_cron
# send if cause of error cannot be determined
generic_error_message = {"status": "error", "message": "There was an error processing the request."}


# server code
# this is basically boilerplate server setup code, based on the course-provided zmq documentation
# establish the context and set up the socket
context = zmq.Context()
socket = context.socket(zmq.REP)
socket.bind("tcp://*:7777")
print("Listening for messages ...")

# listen for messages
try:
    while True:
        request = socket.recv_json()
        if len(request) > 0:
            print("Received request\n", request)
            result = set_cron(request["command"], request["unit"], request["interval"])
            if result == "success":
                reply = {"status": "success", "message": "cron set successfully"}
            else:
                reply = generic_error_message
            socket.send_json(reply)
            print("Listening for messages ...")
        else:
            # if the client somehow connected but the message was lost
            socket.send_json(generic_error_message)

# shutdown server when receiving ctrl-C
except KeyboardInterrupt:
    print("\nShutting down the server ...\n")

# Clear the context and exit
context.destroy()
