document.addEventListener('DOMContentLoaded', function() {
    const registrationForm = document.getElementById('registerForm');
    const loginForm = document.getElementById('loginForm');

    // Function to submit the registration form
    const submitRegistrationForm = () => {
        fetch('/register', {
            method: 'POST',
            body: new FormData(registrationForm),
            headers: { 'Accept': 'application/json' },
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                alert("User successfully registered")
                window.location.href = data.redirect;
            } else if (data.message === "Username already exits") {
                alert("Username already exists");
            } else {
                alert("Failed to process your registration");
            }
        })
        .catch(error => {
            console.error('Error:', error);
        });
    };

    // Function to submit the login form
    const submitLoginForm = () => {
        fetch('/login', {
            method: 'POST',
            body: new FormData(loginForm),
            headers: { 'Accept': 'application/json' },
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                alert("Login successful")
                window.location.href = data.redirect;
            } else if (data.message === "Username or password wrong") {
                alert("Username or password wrong");
            } else {
                alert("Failed to process your login");
            }
        })
        .catch(error => {
            console.error('Error:', error);
        });
    };

    // Event listener for the registration form
    if (registrationForm) {
        registrationForm.addEventListener('submit', function(event) {
            event.preventDefault();
            submitRegistrationForm();
        });
    }

    // Event listener for the login form
    if (loginForm) {
        loginForm.addEventListener('submit', function(event) {
            event.preventDefault();
            submitLoginForm();
        });
    }
});



document.addEventListener('DOMContentLoaded', function() {
    let currentPlayer = 'X';

    function switchPlayer() {
        currentPlayer = currentPlayer === 'X' ? 'O' : 'X';
    }

    async function onCellClick(event) {
        const cell = event.target;
        if (cell.classList.contains('won') || cell.textContent.trim() !== '') {
            // If the cell is in a won mini-board or not empty, ignore the click
            return;
        }

        const boardIndex = cell.getAttribute('data-board');
        const cellIndex = cell.getAttribute('data-cell');
        
        try {
            const response = await fetch('/make_move', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({board_index: boardIndex, cell_index: cellIndex}),
            });
            const result = await response.json();

            if (result.success) {
                updateBoard(result.boards);
                if (result.gameWinner) {
                    alert(`Game Over! Winner: ${result.gameWinner}`);
                } 
                else if(result.draw){
                    alert("It's a draw.");
                }
                else {
                    switchPlayer();
                }
            } else {
                alert(`Invalid move: ${result.error}`);
                console.error(result.error);
            }
        } catch (error) {
            console.error('Error making move:', error);
        }
    }

    function updateBoard(boards) {
        boards.forEach((miniBoard, boardIndex) => {
            miniBoard.forEach((cellValue, cellIndex) => {
                const cell = document.querySelector(`#cell-${boardIndex}-${cellIndex}`);
                if (cellValue === "WON") {
                    cell.textContent = ''; // Clear the cell
                    cell.classList.add('won'); // Mark it visually as part of a won mini-board
                } else {
                    cell.textContent = cellValue;
                }
            });
        });
    }

    const cells = document.querySelectorAll('.cell');
    cells.forEach(cell => cell.addEventListener('click', onCellClick));
});

document.getElementById('restartButton').addEventListener('click', function() {
    fetch('/restart_game', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
    })
    .then(response => response.json())
    .then(data => {
        if(data.success) {
            resetBoardUI();
            // Optionally, reset any end-of-game messages or indicators here
        }
    })
    .catch(error => console.error('Error restarting game:', error));
});


function resetBoardUI() {
    // Reset the text content of each cell and remove the 'won' class if used
    document.querySelectorAll('.cell').forEach(cell => {
        cell.textContent = '';
        cell.classList.remove('won');
    });
    // Reset any game over messages or UI elements indicating the game's end
}


document.addEventListener('DOMContentLoaded', function() {
    // Example for handling the "Start New Game" form submission
    const startGameForm = document.getElementById('startGameForm'); // Ensure this is your form's ID
    startGameForm.addEventListener('submit', function(event) {
        event.preventDefault();
        // Perform the fetch request to '/create_game' endpoint
        // Redirect or handle errors based on the response
    });

    // Similar logic for handling "Join Game" form submission
});

