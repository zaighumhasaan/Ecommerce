from http.server import HTTPServer, SimpleHTTPRequestHandler
import os

class MyHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.path = '/pages/index.html'
        elif self.path == '/shopping':
            self.path = '/pages/shopping.html'
        elif self.path == '/payment':
            self.path = '/pages/payment.html'
        elif self.path == '/contact':
            self.path = '/pages/contact.html'
        else:
            self.send_error(404, "Page Not Found")
            return

        return SimpleHTTPRequestHandler.do_GET(self)

if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    server_address = ('', 8000)
    httpd = HTTPServer(server_address, MyHandler)
    print("🚀 Server started at http://localhost:8000")
    httpd.serve_forever()
