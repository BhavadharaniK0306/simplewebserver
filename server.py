
from http.server import HTTPServer, SimpleHTTPRequestHandler

HOST = "127.0.0.1"
PORT = 8000

class MyHandler(SimpleHTTPRequestHandler):
    pass

server = HTTPServer((HOST, PORT), MyHandler)

print("Simple Webserver Started Successfully!")
print("Server Address: http://127.0.0.1:8000")

try:
    server.serve_forever()
except KeyboardInterrupt:
    print("\nServer Stopped")
    server.server_close()

