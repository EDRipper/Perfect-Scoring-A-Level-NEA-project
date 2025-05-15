# Slide Game - A-level Computer Science NEA

An online puzzle game I built for my A-level Computer Science NEA at Queen Elizabeth's,
Crediton. It scored 74/75. The full write-up (research, design, implementation, testing and
evaluation) is in [`NEA.pdf`](NEA.pdf).

## Synopsis

In my own words from the NEA:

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

The central problem, in my words from the NEA, was ensuring the generated puzzle had only one
solution. I ended up generating networks to hold all possible states of the game and implementing
traversal algorithms to work out the optimal choice of move through this network, which also let me
check whether a desired state was reachable. I also wrote my own one-time-password login system for
the learning, rather than using an off-the-shelf one.

## Stack

A Flask (Python) server renders the game and handles data over AJAX. The client is hand-written
HTML, CSS and JavaScript. Scores were stored in a MySQL leaderboard, with a hand-rolled TOTP-style
one-time-password login. The original site ran on pythonanywhere.

## About this repository and the live demo

The code here is my original assessed NEA work, written by hand. The original public site ran on
pythonanywhere with a MySQL database and a Gmail one-time-password emailer.

For a permanent public showcase I later had an agent redeploy the project. That needed only
portability changes to the hosting, not changes to the game: reading the secret key and database URL
from environment variables, using relative file paths instead of the original absolute pythonanywhere
paths, falling back to a local SQLite store, and adding a `requirements.txt` and `Procfile`. The
leaderboard and the one-time-password email depend on the original credentials and are inactive in
the showcase build. The puzzle itself is fully playable. The original database password was removed
from the public source.

---

If you want similar marks the real effort is in writing up everything you do :)

Good luck! Euan.
