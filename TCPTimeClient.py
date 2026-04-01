import socket
from SendRecv import recv_msg, send_msg

FORMAT = 'utf-8'
HEADER = 64
ADDRESS = (input("Give the IP address to connect to > "), 60000)

# Create socket object and save in client variable
with socket.socket() as client:
    # Connect with server at given address
    client.connect(ADDRESS)
    while True:
        msg = input("> ")

        send_msg(msg, client)

        # If message is exit then terminate client
        if msg == "exit":
            print("[TERMINATING...]")
            break

        # receive message
        answer = recv_msg(client)
        if answer:
            print(f"[RECEIVED FROM SERVER] Message length: {answer[1]}")
            print(f"[SERVER ANSWERED] Answer: {answer[0]}")
