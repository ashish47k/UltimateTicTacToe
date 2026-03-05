from bottle import Bottle, request, template, run, static_file, redirect, response, hook
from beaker.middleware import SessionMiddleware
import json
from game_logic import UltimateTicTacToe
from user_info import User
from game_store import insert_new_game
from random import randint


game_id = 0
session_opts = {
    'session.type': 'file',
    'session.data_dir': './data/sessions',
    'session.auto': True
}

app = Bottle()
game = UltimateTicTacToe()

@app.route('/static/<filename:path>')
def server_static(filename):
    """
    Serves static files from the 'Ultimate_tic_tac_toe/static' directory.
    
    Parameters:
    - filename: The name of the file to serve.
    
    Returns:
    - The static file requested.
    """    
    return static_file(filename, root='sprint2_Ultimate_tic_tac_toe/static')

@app.route('/')
def index():
    """
    Renders the login page template.
    
    Returns:
    - The login page template.
    """
    #return html_manager.serve_login_template()
    return template('sprint2_Ultimate_tic_tac_toe/html_templates/login.tpl')


@app.post('/login')
def login():
    """
    Handles user login, sets session variables upon successful authentication.
    
    Returns:
    - A JSON object indicating success with a redirect path, or failure with an error message.
    """    
    session = request.environ['beaker.session']
    username = request.forms.get('username')
    password = request.forms.get('password')

    success, message = User.authenticate_user(username, password)
    if success:
        session['username'] = username
        session.save()
        global game_id
        game_id = insert_new_game(username,randint(1,500))
        # Changed to return JSON response
        return json.dumps({'success': True, 'redirect': '/game_board'})
    else:
        # Return a JSON object with success status and message
        response.content_type = 'application/json'
        response.status = 401  # Unauthorized
        return json.dumps({'success': False, 'message': message})


@app.get('/register')
def register_get():
    """
    Renders the registration page template.
    
    Returns:
    - The registration page template.
    """

    #return html_manager.serve_register_template()
    return template("sprint2_Ultimate_tic_tac_toe/html_templates/register.tpl")

@app.post('/register')
def register():
    """
    Handles new user registration, sets session variables upon successful registration.
    
    Returns:
    - A JSON object indicating success with a redirect path, or failure with an error message.
    """   
    session = request.environ['beaker.session']
    username = request.forms.get('username')
    password = request.forms.get('password')

    success, message = User.new_player(username, password)
    if success:
        session['username'] = username
        session.save()
        global game_id
        game_id = insert_new_game(username,randint(1,500))
        # Changed to return JSON response
        return json.dumps({'success': True, 'redirect': '/game_board'})
    else:
        # Return a JSON object with success status and message
        response.content_type = 'application/json'
        response.status = 400  # Bad Request
        return json.dumps({'success': False, 'message': message})



@app.post('/make_move')
def make_move():
    """
    Processes a move made by the current player.
    
    Returns:
    - A JSON object indicating the success or failure of the move, with additional game state information as necessary.
    """
    session = request.environ['beaker.session']
    username = session.get('username', None)
    if username is None:
        # If there's no user in the session, return an error
        response.status = 403  # Forbidden
        return {"success": False, "error": "User is not logged in."}

    data = request.json
    if 'board_index' not in data or 'cell_index' not in data:
        response.status = 400  # Bad Request
        return {"success": False, "error": "Missing board_index or cell_index in request."}
    
    board_index = int(data['board_index'])
    cell_index = int(data['cell_index'])
    
    result = game.make_move(board_index, cell_index, game_id)
        
    if not result['success']:
        response.status = 400
        return result
    else:
        # Include the gameWinner in the response if present
        response_body = {
            "success": True,
            "currentPlayer": result["currentPlayer"],
            "boards": result["boards"]
        }
        if "gameWinner" in result:
            response_body["gameWinner"] = result["gameWinner"]
            if result['gameWinner'] == 'X':
                User.update_player(username, win=True, draw=False)
            else:
                User.update_player(username, win=False, draw=False)

        if "draw" in result and result["draw"]:
            response_body["draw"] = True
            User.update_player(username, win = False, draw= True)

        return response_body





@app.post('/restart_game')
def restart_game():
    """
    Restarts the game to its initial state.
    
    Returns:
    - A JSON object indicating the successful restart of the game.
    """
    game.restart_game()  # Assuming 'game' is your UltimateTicTacToe instance
    return {"success": True, "message": "Game has been restarted"}

@app.route('/game_board')
def game_board():
    """
    Renders the game board page template.
    
    Returns:
    - The game board page template.
    """    
    return template("sprint2_Ultimate_tic_tac_toe/html_templates/game_board.tpl")

session_app = SessionMiddleware(app, session_opts)
if __name__ == '__main__':
    run(app=session_app, host='localhost', port=8080)