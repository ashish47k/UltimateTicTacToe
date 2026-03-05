from bottle import Bottle, request, response, static_file, run, template
from game_logic import TicTacToe
from store import register_player, get_player_name

app = Bottle()
game = TicTacToe()


@app.route('/')
def index():
    return static_file('register.html', root='')


@app.route('/register', method='POST')
def register():
    player1_id = request.forms.get('player1_id')
    player1_password = request.forms.get('player1_password')
    player2_id = request.forms.get('player2_id')
    player2_password = request.forms.get('player2_password')

    # Assuming register_player returns True if registration is successful
    success1 = register_player(player1_id, player1_password)
    success2 = register_player(player2_id, player2_password)
    if success1 and success2:
        game.start_new_game(player1_id, player2_id)
        return template('registered.html', player1_id=player1_id, player2_id=player2_id)
    else:
        response.status = 400
        return "Registration Failed"


@app.route('/game')
def game_page():
    return static_file('tic_tac_toe.html', root='')


@app.post('/game/state', method='POST')
def process_game_state():
    data = request.json
    gameState = data.get('gameState')
    currentPlayer = data.get('currentPlayer')

    winner_symbol = game.check_winner(gameState)
    if winner_symbol:
        if winner_symbol == 'X':
            winner_id = game.player1_id
        elif winner_symbol == 'O':
            winner_id = game.player2_id
        else:
            winner_id = 'Draw'  # Set winner_id to 'Draw' if it's a draw
        response.content_type = 'application/json'
        return {'winner': winner_id}
    else:
        return {'message': 'Game is in process'}



@app.post('/make_move')
def make_move():
    data = request.json
    square = data.get('square')
    letter = data.get('letter')

    if square is not None and letter:
        success = game.make_move(square, letter)
        if success:
            return {'status': 'success'}
        else:
            return {'status': 'failure', 'message': 'Invalid move or game over'}
    else:
        response.status = 400
        return {'status': 'failure', 'message': 'Missing square or letter in request'}


if __name__ == '__main__':
    run(app, host='localhost', port=8080, debug=True)
