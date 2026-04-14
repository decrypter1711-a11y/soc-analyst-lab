from http.server import SimpleHTTPRequestHandler, HTTPServer

class CustomRequestHandler(SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        # Format the standard log entry
        message = "%s - - [%s] %s\n" % (
            self.client_address[0],
            self.log_date_time_string(),
            format % args
        )

        # Capture and append the User-Agent header
        user_agent = self.headers.get('User-Agent')
        if user_agent:
            message += f" [User-Agent: {user_agent}]"

        # Print to terminal
        print(message)

def run():
    # Configuration
    server_address = ('', 1717)
    httpd = HTTPServer(server_address, CustomRequestHandler)

    print("--- SOC Analyst Lab Server ---")
    print("Listening on port: 1717")
    print("Files in this directory are now accessible via http://<IP>:1717/")
    print("Press Ctrl+C to stop the server.")

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped by user.")

if __name__ == '__main__':
    run()
