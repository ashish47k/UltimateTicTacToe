<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Ultimate Tic-Tac-Toe</title>
    <link rel="stylesheet" href="/static/style.css">
    <!-- Add FontAwesome CSS -->
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/5.15.3/css/all.min.css">
    <script src="/static/game.js"></script>
    <style>
        /* Additional styling for a gaming feel */
        body {
            background-color: #1a1a1a;
            color: #fff;
            font-family: Arial, sans-serif;
        }

        h1 {
            text-align: center;
            font-size: 2.5rem;
            margin-bottom: 20px;
        }

        #Login {
            max-width: 400px;
            margin: 0 auto;
            padding: 20px;
            background-color: #333;
            border-radius: 10px;
        }

        #registerForm {
            display: flex;
            flex-direction: column;
        }

        .input-container {
            position: relative;
        }

        .icon {
            position: absolute;
            top: 50%;
            left: 10px;
            transform: translateY(-50%);
            color: #fff;
        }

        input[type="text"],
        input[type="password"] {
            padding: 10px 40px 10px 30px;
            margin-bottom: 10px;
            border: none;
            border-radius: 5px;
            background-color: #444;
            color: #fff;
        }

        input[type="text"]:focus,
        input[type="password"]:focus {
            border: 2px solid dodgerblue;
        }

        button[type="submit"] {
            background-color: #ff6600;
            color: #fff;
            border: none;
            border-radius: 5px;
            padding: 10px;
            cursor: pointer;
            transition: background-color 0.3s ease;
        }

        button[type="submit"]:hover {
            background-color: #ff8533;
        }

        #tab-container {
            text-align: center;
            margin-top: 20px;
        }

        #tab-container button {
            background-color: transparent;
            border: none;
            color: #fff;
            cursor: pointer;
            text-decoration: underline;
        }

        #tab-container button:hover {
            color: #ff6600;
        }
    </style>
</head>
<body>
    <h1>Welcome to Ultimate Tic-Tac-Toe</h1>

    <section id="Login">
        <h2>Login</h2>
        <form id="loginForm" action="/login" method="POST">
            <div class="input-container">
                <i class="fas fa-user icon"></i>
                <input class="input-field" type="text" placeholder="Username" name="username" required>
            </div>
            <div class="input-container">
                <i class="fas fa-lock icon"></i>
                <input class="input-field" type="password" placeholder="Password" name="password" required>
            </div>
            <button id="loginButton" type="submit">Login</button>
        </form>
    </section>
    <div id="tab-container">
        <p>If you are a new player, click here to <button onclick="location.href='/register';">Register</button></p>
    </div>
</body>
</html>

