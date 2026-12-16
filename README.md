# dice-game-solver

finds the optimal strategy for a dice game using backward induction, and checks it with a Monte Carlo simulation in Python. 

# the game 
you roll a fair six sided dice and can either keep the number as your pay out or reroll. you'll get a fixed number of rolls and on the last roll you must keep your pay out. 

# the maths 
the key idea is to work backwards from the last roll. let E(n) be the expected pay out, with n rolls left, playing optimally. 

E(1) = 3.5 (there is no choice so it is the average of rolling a fair die)

E(2) = 4.25, it is worth keeping the score if it is above 3, and it worth rerolling if the score is below 3. The worth of rerolling is the average score of the worth (3.5 + 3.5 + 3.5 + 4 + 5 + 6) / 6 =  4.25

E(n) the average over x = 1, ..., 6 of max(x, E(n-1)) because after each roll you take the better of keeping x or rerolling 

# how to run 
python dice-solver.py 

# the results 
an example is shown as:
number of games = 10
number of rolls per game = 3


