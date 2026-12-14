# bind() associates our socket with that IP address and port.

# Creates a socket — an endpoint your program can use for network communication.
# socket.AF_INET
# Specifies IPv4 addressing.
# Other option: AF_INET6 for IPv6.
# socket.SOCK_STREAM
# Specifies a stream socket, which uses TCP.
# Other common option: SOCK_DGRAM, which uses UDP


import socket

# 1. Create
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# 2. Bind
HOST = "127.0.0.1"
PORT = 8080

server_socket.bind((HOST, PORT))

# 3. Listen
server_socket.listen()

print("Server is running...")


# 4. Accept
while True:
    client_socket, client_address = server_socket.accept()

    print(f"Connected to {client_address}")

    # 5. Receive HTTP request
    request = client_socket.recv(1024)

    request_text = request.decode()

    print(request_text)

    # 6. Parse the request line
    request_line = request_text.splitlines()[0]

    # Extract method, path, and HTTP version
    method, path, version = request_line.split()

    print("Method:", method)
    print("Path:", path)
    print("Version:", version)

    # 7. Decide what response to send
    if path == "/":
        status = "200 OK"
        response_body = "Welcome to my homepage!"

    elif path == "/about":
        status = "200 OK"
        response_body = "<h1>Hello Aaditya!</h1><p>This is HTML.</p>"

    else:
        status = "404 Not Found"
        response_body = "Page not found."

    # 8. Build HTTP response
    body_bytes = response_body.encode("utf-8")

    response = (
        f"HTTP/1.1 {status}\r\n"
        "Content-Type: text/html; charset=utf-8\r\n"
        f"Content-Length: {len(body_bytes)}\r\n"
        "Connection: close\r\n"
        "\r\n"
    ).encode("utf-8") + body_bytes

    # 9. Send response
    client_socket.sendall(response)

    # 10. Close client connection
    client_socket.close()

# accept() returns:
# - client_socket: a new socket for communicating with that particular client.
# - client_address: the client's address information.
