# Stone Game

A simple Python game where two players (Human vs CPU) take turns removing stones from a pile. 
The player who removes the last stone wins.

## Features
- Human vs CPU
- CPU uses smart strategy to increase chances of winning
- Input validation with try/except

## How to Run
Run `stone_game.py` using Python 3.x.
 Flow chart in text verison:
Start
  |
  v
Initialize stones = 30
  |
  v
Ask player for name
  |
  v
+-------------------+
| While stones > 0  |
+-------------------+
        |
        v
  Player's Turn:
        |
  - Ask player to remove 1-6 stones
  - Validate input (1-6, <= stones)
  - Subtract from stones
  - Print stones left
        |
  Is stones == 0?
       / \
      Yes  No
      |     |
   Player wins  CPU's Turn
                  |
        ----------------------
        | CPU Strategy:       |
        | If stones % 7 == 0  -> random 1-6
        | Else                -> stones % 7
        ----------------------
                  |
         Subtract stones and print stones left
                  |
        Is stones == 0?
             / \
           Yes   No
           |      |
        CPU wins  Loop back to Player's Turn
                  |
                  v
              End of Loop
  |
  v
Print "Game Over"
