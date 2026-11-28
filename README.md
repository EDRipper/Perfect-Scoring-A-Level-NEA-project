# Slide Game - A-level Computer Science NEA

An online puzzle game I built for my A-level Computer Science NEA at Queen Elizabeth's,
Crediton. It scored 74/75. The full write-up (research, design, implementation, testing and
evaluation) is in [`NEA.pdf`](NEA.pdf).

The submission is a web app, and can be played here: [nea-slide-game.vercel.app](https://nea-slide-game.vercel.app/)
## Synopsis


> For my project I will develop an online puzzle game. This will involve an algorithm to generate
> the puzzle, a database to store scores and a website through which users can interact. To make a
> website and a database, the project will have to involve the setting up of a server and the use of
> several programming languages and frameworks. To limit the scope of the project I will focus on
> singleplayer puzzles.

The puzzle is a slide game inspired by Sudoku and the classic sliding-tile puzzle: the player slides
numbered tiles into the blank space to satisfy a set of equation conditions. The design brief set
out that the game:

- Algorithmically generates singleplayer puzzles.
- Is not a clone of an existing puzzle type (has unique features that change the strategy).
- Provides an engaging mental challenge while remaining accessible to a wide audience.
- Has simple rules and interface that can be understood immediately.
- Is compatible with phones, tablets, and computers across all common browsers, input types and
  aspect ratios.
- Interacts with a database to store records for players, and encrypts any personal data stored in
  the database.

The central problem was ensuring the generated puzzle had only one
solution. I ended up generating networks to hold all possible states of the game and implementing
traversal algorithms to work out the optimal choice of move through this network, which also let me
check whether a desired state was reachable. I also wrote my own one-time-password login system for
the learning, rather than using an off-the-shelf one. These aren't the best solutions, but they implement 
techniques taught in A level classes, which is what scores points. 

## Stack

A Flask (Python) server renders the game and handles data over AJAX. The client is hand-written
HTML, CSS and JavaScript. Scores were stored in a MySQL leaderboard, with a hand-rolled TOTP-style
one-time-password login. The original site ran on pythonanywhere.

## Note

The PDF is my full submission and original work, from before vibecoding existed. The server I was hosting with expired so I've had an agent swap it onto vercel.
It's not pretty or amazing, but it checks all the boxes that examiners look for.
If you want similar marks the real effort is in writing up everything you do :)

Good luck! ~Euan.

PS: drop a ⭐ if you found this useful!
