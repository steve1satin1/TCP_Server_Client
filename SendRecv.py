import socket

FORMAT = 'utf-8'
HEADER = 64


def send_msg(msg: str, conn: socket.socket) -> None:
    """
    Sends message to client
    :param msg: The message to send in string form
    :param conn: The client object of type socket.socket()
    :return: None
    """

    # Transform message to byte form
    byte_msg = msg.encode(FORMAT)
    # Get the byte message length and transform it to byte form
    msg_length = str(len(byte_msg)).encode(FORMAT)
    # Send the length of the message first
    conn.send(msg_length)
    # Send the rest of the message
    conn.send(byte_msg)


def recv_msg(conn: socket.socket):
    """
    Receives a message from established connection
    :param conn: The client object of type socket.socket()
    :return: A tuple of (message: string, message length: int) if an actual message was sent or else None
    """

    # Receive message length
    msg_length = conn.recv(HEADER).decode(FORMAT)
    # If the message has length, it's an actual message so proceed
    if msg_length:
        try:
            # Make it integer
            msg_length = int(msg_length)
        except:
            return "Message length could not change to integer form"
        else:
            # Receive the message and transform it to string type
            msg = conn.recv(msg_length).decode(FORMAT)
            # Return a tuple of the message and the message length
            return msg, msg_length
    else:
        return None
