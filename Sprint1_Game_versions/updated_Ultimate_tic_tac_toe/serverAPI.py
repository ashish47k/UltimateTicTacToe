from bottle import Bottle, request, template, run, static_file, redirect, response, hook
from beaker.middleware import SessionMiddleware
import json
from game_logic import UltimateTicTacToe
from user_info import User


session_opts = {
    'session.type': 'file',
    'session.data_dir': './data/sessions',
    'session.auto': True
}

app = Bottle()
game = UltimateTicTacToe()


@app.route('/static/<filename:path>')
def server_static(filename):
    return static_file(filename, root='static')

@app.route('/')
def index():
    return template('./html_templates/login.tpl')


@app.post('/login')
def login():
    session = request.environ['beaker.session']
    username = request.forms.get('username')
    password = request.forms.get('password')

    success, message = User.authenticate_user(username, password)
    if success:
        session['username'] = username
        session.save()
        game.start_game(username)
        # Changed to return JSON response
        return json.dumps({'success': True, 'redirect': '/game_board'})
    else:
        # Return a JSON object with success status and message
        response.content_type = 'application/json'
        response.status = 401  # Unauthorized
        return json.dumps({'success': False, 'message': message})


@app.get('/register')
def register_get():
    return template("./html_templates/register.tpl")

@app.post('/register')
def register():
    session = request.environ['beaker.session']
    username = request.forms.get('username')
    password = request.forms.get('password')

    success, message = User.new_player(username, password)
    if success:
        session['username'] = username
        session.save()
        # Changed to return JSON response
        return json.dumps({'success': True, 'redirect': '/game_board'})
    else:
        # Return a JSON object with success status and message
        response.content_type = 'application/json'
        response.status = 400  # Bad Request
        return json.dumps({'success': False, 'message': message})


@app.post('/make_move')
def make_move():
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
    
    result = game.make_move(board_index, cell_index)
    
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
                User.update_player(username, win=True)
            else:
                User.update_player(username, win=False)
        return response_body



@app.post('/restart_game')
def restart_game():
    game.restart_game()  # Assuming 'game' is your UltimateTicTacToe instance
    return {"success": True, "message": "Game has been restarted"}



@app.route('/game_board')
def game_board():
    return template('./html_templates/game_board.tpl')



session_app = SessionMiddleware(app, session_opts)
if __name__ == '__main__':
    run(app=session_app, host='localhost', port=8080)