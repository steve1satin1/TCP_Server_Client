import socket
import threading
import datetime
from SendRecv import recv_msg, send_msg

FORMAT = 'utf-8'
HEADER = 64
ADDRESS = ('127.0.0.1', 60000)

# Save socket object in server variable
server = socket.socket()
# Bind the tuple address in server object so it will be available in address 127.0.0.1 at port 60000
server.bind(ADDRESS)


def get_requested_data(request: str) -> str:
    """
    Gets the current date/year/month/day/hour depending on the request
    :param request: string, one of Date/Year/Month/Day/Hour
    :return: The requested data
    """

    date = datetime.datetime.now()
    date_dict = {
        "Date": date.strftime("%d/%m/%Y"),
        "Year": date.strftime("%Y"),
        "Month": date.strftime("%B"),
        "Day": date.strftime("%A"),
        "Hour": date.strftime("%H:%M:%S")
    }

    return date_dict.get(request.title(), "Server can not return the item you requested")


def start() -> None:
    """
    Starts the server. For every client starts a new thread.
    :return: None
    """

    server.listen()
    while True:
        print(f"[SERVER LISTENING] IP: {ADDRESS[0]}")
        # Accept client and create a new socket object to communicate with the established connection
        conn, address = server.accept()

        # Start a new Thread to handle connection
        thread = threading.Thread(target=handle_client, args=[conn, address])
        thread.start()

        print(f"[SERVER ACCEPTED CONN] New connection IP: {address[0]}")
        print(f"[SERVER ACCEPTED CONN] Active connections: {threading.active_count() - 1}")


def handle_client(conn: socket.socket, address: tuple) -> None:
    """
    Handles its client. Every thread will run this function for every client.
    :param conn: New socket object usable to send and receive data on the connection
    :param address: tuple of (New socket ip, New socket port)
    :return: None
    """
    while True:

        # Receive the message from client
        answer = recv_msg(conn)
        # If the answer is not None the client actually sent message
        if answer:
            msg = answer[0]
            print(f"[SERVER RECEIVED] {msg}")

            # close connection
            if answer[0] == "exit":
                print(f"[SERVER CLOSING CONNECTION] Client IP: {address[0]}")
                conn.close()
                break

            # get the answer for the client
            returned_data = get_requested_data(msg)

            # send message to client
            send_msg(returned_data, conn)


start()
