from http.server import HTTPServer, SimpleHTTPRequestHandler

HOST = "127.0.0.1"
PORT = 8000

server = HTTPServer((HOST, PORT), SimpleHTTPRequestHandler)

print("Server started successfully!")
print("Open http://127.0.0.1:8000 in your browser")

server.serve_forever()