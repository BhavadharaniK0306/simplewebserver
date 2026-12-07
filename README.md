# EX01 Developing a Simple Webserver
## Date:

## AIM:
To develop a simple webserver to serve html pages and display the list of protocols in TCP/IP Protocol Suite.

## DESIGN STEPS:
### Step 1: 
HTML content creation.

### Step 2:
Design of webserver workflow.

### Step 3:
Implementation using Python code.

### Step 4:
Import the necessary modules.

### Step 5:
Define a custom request handler.

### Step 6:
Start an HTTP server on a specific port.

### Step 7:
Run the Python script to serve web pages.

### Step 8:
Serve the HTML pages.

### Step 9:
Start the server script and check for errors.

### Step 10:
Open a browser and navigate to http://127.0.0.1:8000 (or the assigned port).

## PROGRAM:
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



## OUTPUT:
<img width="1920" height="865" alt="Screenshot (12)" src="https://github.com/user-attachments/assets/0c61bf14-e3dc-415a-af47-a1c3b1959a17" />



## RESULT:
The program for implementing simple webserver is executed successfully.
