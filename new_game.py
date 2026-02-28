from player import Player
import random
import datetime

class SpinningGame():
    def __init__(self, players_data, shared_history):
        self.players_list = players_data
        self.history_game = shared_history# for game history
        self.start_time = None
        self.board = None
        self.x = None  # board size_table
        self.p1 = None
        self.p2 = None
        self.p1_obj = None  # to store player object for score updates
        self.p2_obj = None  # to store player object for score updates
        self.player = None  # current player
        self.Round = 1
        self.base = 0
        self.real_num = {}  # for the check_win function, and for insert_num
        
        
        
    def save_game_data(self, winner, loser):
        time_b = datetime.datetime.now()#start time
        
        duration = time_b - self.start_time 
        game_time = duration.total_seconds()
        
        time_a = self.start_time.strftime("%d/%m/%Y %H:%M:%S")
        
        self.history_game[time_a] = {
            "DATE": time_a,
            "Rounds": self.Round,
            "Winner": winner,
            "Loser": loser,
            "Duration": game_time
        }
        return self.history_game
    def pick_player(self):
        """Pick two players for the game"""
        while True:
            print('''                                                            ==============================
                                                            =         MAIN MENU          =
                                                            ==============================
            ''')
            for i, player in enumerate(self.players_list, 1):  # show all the player and age
                print(f"{i}) {player.name} (Age: {player.age})")
            try:
                id_1 = int(input("your first player:(his number!)>>>>>")) - 1  # the index start from 1
                id_2 = int(input("your second player:(number!)>>>>>>")) - 1
                if id_1 == id_2:
                    print("Error: you pick the same player twice, again")
                    continue  # back to the start
                
                p1_obj = self.players_list[id_1]  # extract the data
                p2_obj = self.players_list[id_2]
                
                age_gap = abs(p1_obj.age - p2_obj.age)  # i want absolute value
                
                if age_gap > 10:
                    print(f"Error: your abs between both player is more then 10,try again!") 
                    return None
                else:
                    self.p1_obj = p1_obj  
                    self.p2_obj = p2_obj 
                    self.p1 = p1_obj.name
                    self.p2 = p2_obj.name
                    
                    p1_info = f"player 1: {p1_obj.name}, Score: {p1_obj.score}"
                    p2_info = f"player 2: {p2_obj.name}, Score: {p2_obj.score}"
                    
                    print(p1_info)
                    print(p2_info)
                    
                    return [self.p1, self.p2]
            except (ValueError, IndexError):
                print("Error: invaild input please ente a vaild number!")
    
    def setup_board(self):
        """Setup the board size"""
        print('''
    ===============================
    Welcome to Spinning Board Game!
    ===============================
    ''')
        
        # the board size_table
        while True:
            self.x = input("Choose board size_table (3-10): ")
            try:
                self.x = int(self.x)
                match self.x:
                    case n if 3 <= n <= 10:
                        break
                    case _:
                        print("Please enter a number between 3 and 10.")
            except ValueError:
                print("Please enter a valid number(not letter).")
        
        # index for the table
        self.board = [["" for _ in range(self.x)] for _ in range(self.x)]
    
    def print_board(self):
        """Print the board"""
        size_table = len(self.board)
        # up border
        print("┌" + "──────────────┬" * (size_table - 1) + "──────────────┐")
        
        # rows
        for row in range(size_table):
            # Cell content row - display the number centered
            row_content = "│"
            for col in range(size_table):
                # Center the number in 7 characters
                cell_value = str(self.board[row][col])
                row_content += f"{cell_value:^14}│"  # i choose 14 so that all the text wil fit in
            print(row_content)
            
            # middle border (between rows) or bottom border
            match row:
                case n if n < size_table - 1:
                    print("├" + "──────────────┼" * (size_table - 1) + "──────────────┤")
                case _:
                    print("└" + "──────────────┴" * (size_table - 1) + "──────────────┘")
    
    def random_base(self):
        """Generate random base for the round"""
        self.base = random.randint(2, 10)
        print(f'''= = = = = = = = = = = = = = = = = = = = = = =
    your base for round {self.Round} is >>>> {self.base} <<
    = = = = = = = = = = = = = = = = = = = = = = =''')
    
    def input_option(self):
        """Get player's action choice"""
        y_option = input('''choose your action:
        1) Insert Number
        2) Rotste Board Clockwise
        3) Rotate Board Counter-Clockwise
        >''')
        return y_option
    
    def convert_to_decimal(self, s_num, base):
        """Convert number from any base to decimal - internal function"""
        if '.' in s_num:
            integer_part_str, decimal_part_str = s_num.split('.')
        else:
            integer_part_str = s_num
            decimal_part_str = ""

        # Calculate the integer part
        total_val = int(integer_part_str, base)

        # Calculate the fractional part
        decimal_val = 0.0
        for i, digit_char in enumerate(decimal_part_str):
            real_digit = int(digit_char, base)
            power = -(i + 1)
            decimal_val += real_digit * (base ** power)

        return total_val + decimal_val
    
    def check_win(self, g_row, d_col):
        """Check if current move results in a win"""
        first_in_the_row = self.real_num.get((g_row, 0))
        if first_in_the_row is not None:  # check empty
            is_win = True
            for i in range(1, self.x):  # for row
                if self.real_num.get((g_row, i)) != first_in_the_row:
                    is_win = False
                    break
            if is_win: 
                # # Add 3 points to winner, subtract 1 from loser
                if self.player == self.p1:
                    winner_obj = self.p1_obj
                    loser_obj = self.p2_obj
                    loser_name = self.p2 # for game history
                else:
                    winner_obj = self.p2_obj
                    loser_obj = self.p1_obj
                    loser_name = self.p1 # for game history
                
                # upadte score
                winner_obj.score += 3        # winner get 3 point
                
                if loser_obj.score > 0:      # check if is not under 0
                    loser_obj.score -= 1     # loser lose 1 point
                self.save_game_data(winner=self.player, loser=loser_name)
                print(f'''GAME OVER! player {self.player} win the game
                \n=== FINAL SCORES ===
                {self.p1}: {self.p1_obj.score} points
                {self.p2}: {self.p2_obj.score} points"
                Winner: {self.player}!''')
                raise SystemExit  # exit from the game
        
        
        first_in_col = self.real_num.get((0, d_col))
        if first_in_col is not None:
            is_win = True
            for r in range(1, self.x):  # for col
                if self.real_num.get((r, d_col)) != first_in_col:
                    is_win = False
                    break
            if is_win: 
                if self.player == self.p1:
                    self.p1_obj.score += 3
                    self.p2_obj.score -= 1
                    loser_name = self.p2#for game history
                else:
                    self.p2_obj.score += 3
                    self.p1_obj.score -= 1
                    loser_name = self.p1#for game history
                
                self.save_game_data(winner=self.player, loser=loser_name)
                print(f'''GAME OVER! player {self.player} win the game
                \n=== FINAL SCORES ===
                {self.p1}: {self.p1_obj.score} points
                {self.p2}: {self.p2_obj.score} points"
                Winner: {self.player}!''')
                raise SystemExit  # exit from the game
        
        
        if g_row == d_col:
            first_main = self.real_num.get((0, 0))
            if first_main is not None:
                is_win = True
                for i in range(1, self.x):  # for the first diagonal line
                    if self.real_num.get((i, i)) != first_main:
                        is_win = False
                        break
                if is_win: 
                    if self.player == self.p1:
                        self.p1_obj.score += 3
                        self.p2_obj.score -= 1
                        loser_name = self.p2#for game history
                    else:
                        self.p2_obj.score += 3
                        self.p1_obj.score -= 1
                        loser_name = self.p1#for game history
                    
                    self.save_game_data(winner=self.player, loser=loser_name)
                    
                    print(f'''GAME OVER! player {self.player} win the game
                    \n=== FINAL SCORES ===
                    {self.p1}: {self.p1_obj.score} points
                    {self.p2}: {self.p2_obj.score} points"
                    Winner: {self.player}!''')
                    raise SystemExit  # exit from the game
        
        if g_row + d_col == self.x - 1:
            first_anti = self.real_num.get((0, self.x - 1))
            if first_anti is not None:
                is_win = True
                for i in range(1, self.x):  # secoend diadonal line
                    if self.real_num.get((i, self.x - 1 - i)) != first_anti:
                        is_win = False
                        break
                if is_win: 
                    if self.player == self.p1:
                        self.p1_obj.score += 3
                        self.p2_obj.score -= 1
                        loser_name = self.p2#for game history
                    else:
                        self.p2_obj.score += 3
                        self.p1_obj.score -= 1
                        loser_name = self.p1#for game history
                    
                    self.save_game_data(winner=self.player, loser=loser_name)
                    print(f'''GAME OVER! player {self.player} win the game
                    \n=== FINAL SCORES ===
                    {self.p1}: {self.p1_obj.score} points
                    {self.p2}: {self.p2_obj.score} points"
                    Winner: {self.player}!''')
                    raise SystemExit  # exit from the game
                    
        return None  # no win
    
    def insert_num(self):
        """Insert a number into the board - inside we have convert_decimal function and check_win"""
        while True:
            g_row = int(input("Choose row:"))
            match g_row:
                case n if g_row > self.x:
                    print("ohh to big, try again>>>")  
                case n if g_row <= 0:
                    print("not good, try again(remmeber the index stat from 1)")
                case _:
                    g_row -= 1
                    break
        
        while True:
            d_col = int(input("Choose column:")) 
            match d_col:
                case n if d_col > self.x:
                    print("ohh to big, try again>>>")  
                case n if d_col <= 0:
                    print("not good, try again(remmeber the index stat from 1)") 
                case _:
                    d_col -= 1
                    break
        
        while self.board[g_row][d_col] != "":  # check if the cell is full
            print("This cell is already ful! Please choose a different cell.")
            g_row = int(input("Choose row:"))
            while g_row > self.x or g_row <= 0:
                print("ohh invalid row, try again")
                g_row = int(input("Choose row:"))
            g_row -= 1
            d_col = int(input("Choose column:"))
            while d_col > self.x or d_col <= 0:
                print("invalid column, try again")
                d_col = int(input("Choose column:"))
            d_col -= 1
            
        while True:
            s_num = input("Enter number:")
            ok = True
            for char in s_num:
                if char == ".":
                    continue
                digit = int(char)
                match digit:
                    case n if digit >= self.base:
                        print("One of the digits is too big for the selected base")
                        ok = False
                        break
                    case _:
                        pass
            if ok:
                break
                
        self.board[g_row][d_col] = s_num + f" (B:{self.base})"
        self.real_num[(g_row, d_col)] = s_num
        
        decimal_value = self.convert_to_decimal(s_num, self.base)
        self.real_num[(g_row, d_col)] = decimal_value
        self.print_board()
        self.check_win(g_row, d_col)
    
    def check_space(self):
        """Check if board is full"""
        for row in self.board:
            for cell in row:
                if cell == "":
                    return False  # there is a free cell
        self.p1_obj.score += 1
        self.p2_obj.score += 1
        self.save_game_data(winner="Tie", loser="Tie")#for game history
        
        
        print(f'''GAME OVER! The board is full - IT'S A TIE!
        \n=== FINAL SCORES ===
        {self.p1}: {self.p1_obj.score} points
        {self.p2}: {self.p2_obj.score} points
        Result: TIE - Each player gets 1 point!''')
        raise SystemExit  # no more space
    
    
    def update_real_num(self, rotation_type, remainder):
        """Update real_num positions after rotation"""
        if remainder == 0:
            return  # no need update
        
        new_real_num = {}
        
        for (i, j), value in self.real_num.items():
            if rotation_type == 'clockwise':
                if remainder == 1:  
                    new_i, new_j = j, self.x - 1 - i
                elif remainder == 2: 
                    new_i, new_j = self.x - 1 - i, self.x - 1 - j
                elif remainder == 3: 
                    new_i, new_j = self.x - 1 - j, i
            else:  # counter-clockwise
                if remainder == 1:  
                    new_i, new_j = self.x - 1 - j, i
                elif remainder == 2: 
                    new_i, new_j = self.x - 1 - i, self.x - 1 - j
                elif remainder == 3:  
                    new_i, new_j = j, self.x - 1 - i
            
            new_real_num[(new_i, new_j)] = value
        
        self.real_num = new_real_num
    
    def Rotate_clockwise(self):
        """Rotate board clockwise"""
        z_input = int(input("choose how many times? "))
        remainder = z_input % 4
        
        if remainder == 1:  # right (90 degrees)
            new_board = [[0 for _ in range(self.x)] for _ in range(self.x)]
            for i in range(self.x):
                for j in range(self.x):  # all the step to the formula
                    new_board[j][self.x - 1 - i] = self.board[i][j]  # formula: j move to i spot and x - i - 1
            for i in range(self.x):  # for the new table
                for j in range(self.x):
                    self.board[i][j] = new_board[i][j]
            self.update_real_num('clockwise', remainder)
            return self.board
            
        if remainder == 2:  # (180 degrees)
            new_board = [[0 for _ in range(self.x)] for _ in range(self.x)]
            for i in range(self.x):
                for j in range(self.x):  # all the step to the formula
                    new_board[self.x - 1 - i][self.x - 1 - j] = self.board[i][j]  # formula: x - 1 - i and x - 1 - j
            for i in range(self.x):  # for the new table
                for j in range(self.x):
                    self.board[i][j] = new_board[i][j]
            self.update_real_num('clockwise', remainder)
            return self.board
            
        if remainder == 3:  # three right (270 degrees)
            new_board = [[0 for _ in range(self.x)] for _ in range(self.x)]
            for i in range(self.x):
                for j in range(self.x):  # all the step to the formula
                    new_board[self.x - 1 - j][i] = self.board[i][j]  # formula: x - 1 - j move to i spot
            for i in range(self.x):  # for the new table
                for j in range(self.x):
                    self.board[i][j] = new_board[i][j]
            self.update_real_num('clockwise', remainder)       
            return self.board
            
        if remainder == 0:
            print("ohh you didn't do nothing, maybe next time :)")
            return self.board
        return remainder
    
    def Rotate_CounterClockwise(self):
        """Rotate board counter-clockwise"""
        f_input = int(input("choose how many times? "))
        remainder = f_input % 4
        
        if remainder == 1:  # one to the left (90 degrees)
            new_board = [[0 for _ in range(self.x)] for _ in range(self.x)]
            for i in range(self.x):
                for j in range(self.x):  # all the step to the formula
                    new_board[self.x - 1 - j][i] = self.board[i][j]  # formula: x - 1 - j move to i spot
            for i in range(self.x):  # for the new table
                for j in range(self.x):
                    self.board[i][j] = new_board[i][j]
            self.update_real_num('counter', remainder)
            return self.board
            
        if remainder == 2:  # two rotations (180 degrees)
            new_board = [[0 for _ in range(self.x)] for _ in range(self.x)]
            for i in range(self.x):
                for j in range(self.x):  # all the step to the formula
                    new_board[self.x - 1 - i][self.x - 1 - j] = self.board[i][j]  # formula: x - 1 - i and x - 1 - j
            for i in range(self.x):  # for the new table
                for j in range(self.x):
                    self.board[i][j] = new_board[i][j]
            self.update_real_num('counter', remainder)
            return self.board
            
        if remainder == 3:  # three to the left (270 degrees)
            new_board = [[0 for _ in range(self.x)] for _ in range(self.x)]
            for i in range(self.x):
                for j in range(self.x):  # all the step to the formula
                    new_board[j][self.x - 1 - i] = self.board[i][j]  # formula: j move to i spot and x - i - 1
            for i in range(self.x):  # for the new table
                for j in range(self.x):
                    self.board[i][j] = new_board[i][j]
            self.update_real_num('counter', remainder)
            return self.board
            
        if remainder == 0:
            print("ohh you didn't do nothing, maybe next time :)")
            return self.board
    
    def play(self):
        """Main method"""
        # 1. Setup board and pick players
        names = self.pick_player()
        if names is None: # to exit for abs > 10
            return
        
        self.setup_board()
        
        # 2. Extract names from the list to local variables
        self.p1 = names[0]
        self.p2 = names[1]
        
        self.player = self.p1
        self.Round = 1
        
        self.print_board()       
        self.random_base()

        self.start_time = datetime.datetime.now()
            
        
        while True:  # main loop
            result = self.input_option()
            
            if result == "1":
                self.insert_num()
                self.check_space()
                
                # trasfer player
                if self.player == self.p1:
                    self.player = self.p2
                else:
                    self.player = self.p1
                    self.Round += 1
                    self.random_base()  # base foe new round
                
            if result == "2":
                self.Rotate_clockwise()
                self.print_board()
            if result == "3":
                self.Rotate_CounterClockwise()
                self.print_board()
            
            print(f'''
    - - - - - - - - - - - - 
    Player {self.player} turn
    - - - - - - - - - - - - 
            ''')
            self.print_board()
