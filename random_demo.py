import random 

# Generate a random number from 1 to 100
random_number = random.uniform( 1,100)
print(random_number)



# Generate a random integer number from 1 to 100
"""random_number = random.randint(1, 100)

print(random_number)

import random
import time

# Function to print a banner
def banner():
    print('''\n\n\n\t██╗  ██╗ █████╗ ███╗   ██╗██████╗      ██████╗██████╗ ██╗ ██████╗██╗  ██╗███████╗████████╗     ██████╗  █████╗ ███╗   ███╗███████╗
\t██║  ██║██╔══██╗████╗  ██║██╔══██╗    ██╔════╝██╔══██╗██║██╔════╝██║ ██╔╝██╔════╝╚══██╔══╝    ██╔════╝ ██╔══██╗████╗ ████║██╔════╝
\t███████║███████║██╔██╗ ██║██║  ██║    ██║     ██████╔╝██║██║     █████╔╝ █████╗     ██║       ██║  ███╗███████║██╔████╔██║█████╗  
\t██╔══██║██╔══██║██║╚██╗██║██║  ██║    ██║     ██╔══██╗██║██║     ██╔═██╗ ██╔══╝     ██║       ██║   ██║██╔══██║██║╚██╔╝██║██╔══╝  
\t██║  ██║██║  ██║██║ ╚████║██████╔╝    ╚██████╗██║  ██║██║╚██████╗██║  ██╗███████╗   ██║       ╚██████╔╝██║  ██║██║ ╚═╝ ██║███████╗
\t╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝╚═════╝      ╚═════╝╚═╝  ╚═╝╚═╝ ╚═════╝╚═╝  ╚═╝╚══════╝   ╚═╝        ╚═════╝ ╚═╝  ╚═╝╚═╝     ╚═╝╚══════╝ ''')
       

while True:  # Main loop for starting the game as per user's choice
    banner()
    # Get user's choice
    choice = int(input('\t\t\t\t\t\t1. Play\n\t\t\t\t\t\t2. How to play\n\t\t\t\t\t\t3. Exit\n\n\t\t\t\t\t\tEnter your choice: '))
    
    if choice == 1:  # This condition starts the game
        player_name = str(input('Enter your name: '))
        print('\n'*3, 'Welcome', player_name)
        score = 0

        while True:  # Loop to check if the player is out or not
            cpu_guess = random.randint(1, 6)

            while True:  # Loop to check if the user's input is between 1 to 6
                player_guess = int(input('Enter your run: '))

                if player_guess > 6 or player_guess < 0:
                    print('Invalid run!!')
                else:
                    break

            if player_guess == cpu_guess:  # Values are matched, then the user is out
                print(player_name, 'out!!!')
                print('Your final score is ', score)
                break

            else:  # Score is increased as per the user's choice
                print('Computer run is', cpu_guess)
                score += player_guess
                print('Your score is', score)
                print()

    elif choice == 2:
        print('\n'*3)
        print("\t\t\t██╗███╗   ██╗███████╗████████╗██████╗ ██╗   ██╗ ██████╗████████╗██╗ ██████╗ ███╗   ██╗███████╗
\t\t\t██║████╗  ██║██╔════╝╚══██╔══╝██╔══██╗██║   ██║██╔════╝╚══██╔══╝██║██╔═══██╗████╗  ██║██╔════╝
\t\t\t██║██╔██╗ ██║███████╗   ██║   ██████╔╝██║   ██║██║        ██║   ██║██║   ██║██╔██╗ ██║███████╗
\t\t\t██║██║╚██╗██║╚════██║   ██║   ██╔══██╗██║   ██║██║        ██║   ██║██║   ██║██║╚██╗██║╚════██║
\t\t\t██║██║ ╚████║███████║   ██║   ██║  ██║╚██████╔╝╚██████╗   ██║   ██║╚██████╔╝██║ ╚████║███████║
\t\t\t╚═╝╚═╝  ╚═══╝╚══════╝   ╚═╝   ╚═╝  ╚═╝ ╚═════╝  ╚═════╝   ╚═╝   ╚═╝ ╚═════╝ ╚═╝  ╚═══╝╚══════╝
                                                                                              ")
        print('\t\t\t\tMODE\n\t\t\t\t\tIt is a single-player game (a player vs a computer)\n\n\t\t\t\tGAME\n\t\t\t\t\tFirst, the computer makes a move, and then the player can choose a number between 1 - 6.\n\t\t\t\t\tWhen a player and computer give the same number, the player is out\n\n\t\t\t\tSCORE\n\t\t\t\t\tEach time the player gives another number, the score is added up.\n\n')

    elif choice == 3:
        print('Thank you for playing !!')
        time.sleep(10)
        break

    else:
        print('*'*5 + "Invalid choice!!!" + '*'*5)
"""