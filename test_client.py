import zmq
import time


command_line = ('/opt/miniconda3/bin/python '
                '~/PycharmProjects/directory_watcher/dirwatch.py '
                '-d /Users/andrewberger/cs361-samples')

command_dict = {"command": command_line, "unit": "day", "interval": 2}


def main():
    # this is basically boilerplate request setup code, based on the course-provided zmq documentation
    # establish the context, set up a request socket, and connect to the server
    context = zmq.Context()
    socket = context.socket(zmq.REQ)
    socket.connect("tcp://localhost:7777")

    # send the sample data
    print("\nSending", command_dict)
    socket.send_json(command_dict)  # use send_json since all requests will be in JSON format

    # get the reply from the server
    reply = socket.recv_json()
    print("Full reply:", reply)

    time.sleep(5)  # so that we can see each request more clearly on the video demo


if __name__ == "__main__":
    main()
