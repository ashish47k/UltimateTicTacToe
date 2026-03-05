from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from urllib.parse import parse_qs

hostName = "localhost"
serverPort = 8080

class ServerAPI(BaseHTTPRequestHandler):
    """
    ServerAPI acts as the HTTP request handler, providing stubs for future implementation
    of game and player management functionalities.
    """

    def _send_response(self, message, content_type="application/json", status_code=200):
        """
        Sends a HTTP response to the client.

        Args:
            message: The message or data to send in the response.
            content_type (str): The MIME type of the response.
            status_code (int): The HTTP status code of the response.
        """
        pass

    def _parse_post_data(self):
        """
        Parses POST data from the HTTP request.

        Returns:
            A dictionary containing the parsed data.
        """
        pass

    def do_POST(self):
        """
        Handles POST requests. Determines the action based on the request path.
        """
        pass

    def user_login(self, data):
        """
        Handles user login requests.

        Args:
            data: The data received from the POST request.
        """
        pass

    def register_player(self, data):
        """
        Handles requests for player registration.

        Args:
            data: The data received from the POST request.
        """
        pass

    def add_player_to_game(self, data):
        """
        Adds a player to a game.

        Args:
            data: The data received from the POST request.
        """
        pass

    def start_new_game(self, data):
        """
        Starts a new game and initializes game state.

        Args:
            data: The data received from the POST request.
        """
        pass

    def make_move(self, data):
        """
        Records a player's move in the current game.

        Args:
            data: The data received from the POST request.
        """
        pass

    def do_GET(self):
        """
        Handles GET requests. Determines the action based on the request path.
        """
        pass

    def check_move(self, query_components):
        """
        Checks the move made by a player in a game.

        Args:
            query_components: The query parameters received from the GET request.
        """
        pass

    def check_game_end(self, query_components):
        """
        Checks if the current game has ended.

        Args:
            query_components: The query parameters received from the GET request.
        """
        pass

if __name__ == "__main__":
    webServer = HTTPServer((hostName, serverPort), ServerAPI)
    print(f"Server started http://{hostName}:{serverPort}")

    try:
        webServer.serve_forever()
    except KeyboardInterrupt:
        webServer.server_close()
        print("Server stopped.")
