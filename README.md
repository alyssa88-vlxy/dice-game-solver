# dice-game-solver

finds the optimal strategy for a dice game using backward induction, and checks it with a Monte Carlo simulation in Python. 

## the game 
you roll a fair six sided dice and can either keep the number as your pay out or reroll. you'll get a fixed number of rolls and on the last roll you must keep your pay out. 

the program also compares what would happen if a strategy of always keeping the first roll was employed.

## the maths 
the key idea is to work backwards from the last roll. let E(n) be the expected pay out, with n rolls left, playing optimally. 

E(1) = 3.5 (there is no choice so it is the average of rolling a fair die)

E(2) = 4.25, it is worth keeping the score if it is above 4, and it worth rerolling if the score is below 5. The worth of rerolling is the average score of the worth (3.5 + 3.5 + 3.5 + 4 + 5 + 6) / 6 =  4.25

E(n) the average over x = 1, ..., 6 of max(x, E(n-1)) because after each roll you take the better of keeping x or rerolling 

## how to run 
python dice_solver.py 


you will be asked for the number of games and rolls. 

## the results 
a test was run with the number of games as 100,000 and the number of rolls per game being 3. 

the expected pay out is calculated to be 4.6666667. 

the average pay out is 4.67379 

the average pay out when only keeping the first roll is 3.50019. 

the results are correct to 2 decimal places and supports the backward induction process. 

![Strategy comparison](strat_comparison.png)



