document.addEventListener('DOMContentLoaded', function() {
    const registrationForm = document.getElementById('registerForm');
    const loginForm = document.getElementById('loginForm');

    // Function to handle form submission via AJAX
    const submitForm = (form, url) => {
        fetch(url, {
            method: 'POST',
            body: new FormData(form),
            headers: { 'Accept': 'application/json' },
        })
        .then(response => {
            if (!response.ok) {
                throw new Error('Network response was not ok');
            }
            return response.json();
        })
        .then(data => {
            if (data.success) {
                alert('Success!');
                window.location.href = data.redirect; // Redirect to game board or appropriate page
            } else {
                alert(data.message); // Show error message
            }
        })
        .catch(error => {
            console.error('Error:', error);
            alert('Failed to process your request.');
        });
    };

    if (registrationForm) {
        registrationForm.addEventListener('submit', function(e) {
            e.preventDefault();
            submitForm(registrationForm, '/register'); // Assuming '/register' is the endpoint
        });
    }

    if (loginForm) {
        loginForm.addEventListener('submit', function(e) {
            e.preventDefault();
            submitForm(loginForm, '/login'); // Assuming '/login' is the endpoint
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
                } else {
                    switchPlayer();
                }
            } else {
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

function getGameIdFromUrl() {
    const params = new URLSearchParams(window.location.search);
    return params.get('gameId'); // Make sure the game ID is passed in the URL
}

function resetBoardUI() {
    // Reset the text content of each cell and remove the 'won' class if used
    document.querySelectorAll('.cell').forEach(cell => {
        cell.textContent = '';
        cell.classList.remove('won');
    });
    // Reset any game over messages or UI elements indicating the game's end
}
