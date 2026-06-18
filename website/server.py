import http.server
import os
import sys

class CleanURLHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        path = self.translate_path(self.path)
        if os.path.isfile(path):
            return http.server.SimpleHTTPRequestHandler.do_GET(self)
        html_path = path + '.html'
        if os.path.isfile(html_path):
            self.path = self.path + '.html'
            return http.server.SimpleHTTPRequestHandler.do_GET(self)
        if self.path.endswith('/'):
            index_path = os.path.join(path, 'index.html')
            if os.path.isfile(index_path):
                return http.server.SimpleHTTPRequestHandler.do_GET(self)
        self.send_error(404)

if __name__ == '__main__':
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    server = http.server.HTTPServer(('', port), CleanURLHandler)
    print(f"Serving on http://0.0.0.0:{port}")
    server.serve_forever()
