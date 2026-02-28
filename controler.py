import random
import datetime
import unittest
from hall_of_fame import hall_of_fame
from player_mang import Playermanager
from new_game import SpinningGame
from player import Player


def enter_game():
    print('''                                                        ==============================
                                                        =         MAIN MENU          =
                                                        ==============================
        
                                    1) New Game

                                    2) Player Management
        
                                    3) Hall Of Fame

                                    4) Game History
        
                                    5) Exit  ''')
    while True:
        try:
            first_choise = int(input("choose your option:"))
            if first_choise >= 1 and first_choise <= 5:
                return first_choise
            else:
                print("Error: Number must be between 1 and 5. Try again.")
            
        except:
            print("Error: Your input is invalid, try again")
    
my_players = [
    Player("Avi", 20, "A", 100),
    Player("Ziv", 22, "B", 500),
    Player("Dana", 19, "A", 300),
    Player("Ron", 25, "C", 450),
    Player("Gal", 30, "B", 600),
    Player("Eli", 21, "A", 50)
]
global_history = {}
# main loop
while True:
    choice = enter_game()  # Display menu and get choice
    
    if choice == 1:
        # New Game
        
        game = SpinningGame(my_players, global_history) 
        try:
            game.play()
        except SystemExit:
            print("\nGame ended! Returning to main menu...")
            
    elif choice == 2:
        # Player Management
        manager = Playermanager(my_players)
        manager.player_management_menu()
        
    elif choice == 3:
         # Hall of Fame
        hall = hall_of_fame()
        hall.hall_player_print(my_players)
        
    elif choice == 4:
        print("\n=== GAME HISTORY ===")
        if not global_history:
            print("No games played yet.")
        else:
            for date_key, data in global_history.items():
                print(f"Date: {date_key}")
                print(f"  Winner:   {data['Winner']}")
                print(f"  Loser:    {data['Loser']}")
                print(f"  Duration: {int(data['Duration'])} seconds")
                print(f"  Rounds:   {data['Rounds']}")
                print("_" * 15)
        
    elif choice == 5:
        # Exit
        print("Thanks for playing! Goodbye!")
        break