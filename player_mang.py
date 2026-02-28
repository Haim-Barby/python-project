from player import Player

class Playermanager:
    def __init__(self, players_data):
        self.players_list = players_data
        self.groups_registry = set(p.group for p in players_data)#colect evry group name ans prevent double
        #for sub group
        self.sub_groups_registry = {}#ampty list
        for p in players_data:
            if p.group not in self.sub_groups_registry:
                self.sub_groups_registry[p.group] = set()#prevent double
            if p.sub_group:
                self.sub_groups_registry[p.group].add(p.sub_group)

    def add_player(self):
        # get player name
        while True:
            name1 = input("Enter player name: ")
            name_exists = False
            for player in self.players_list:
                if player.name == name1:
                    name_exists = True
                    break
            if name_exists:
                print("Error: This name is already taken! Try again.")
                continue
            break
        
        # main group select
        group1 = None         # default: No group
        sub_group_input = None # "": No sub-group

        while True:
            # allow user  to skip group attached
            print("Pick a group? (Press '1' to see options, or ENTER for NO GROUP): ")
            user_input = input(">> ")
            
            # check if user want no group
            if user_input.strip() == "":
                print("-> Player will be independent (No Group).")
                group1 = None
                break 
            
            # list of groups
            if user_input == "1":
                print("\nAvailable groups:")
                if not self.groups_registry:
                    print("  (No groups created)")
                else:
                    for i, group in enumerate(self.groups_registry, 1): # enumerate runs the numbers
                        print(f"{i}) {group}")
                continue # go back to start of loop

            # valid if group exist
            if user_input in self.groups_registry:
                group1 = user_input
                break 
            else:
                print(f"Error: Group '{user_input}' doesn't exist. Try again.")
        
        # sub-Group Select 
        if group1 is not None:
            # check if the chosen group has sub-group
            if group1 in self.sub_groups_registry and len(self.sub_groups_registry[group1]) > 0:
                print(f"\nGroup '{group1}' has sub-groups.")
                print("select one from the list under, or press enter to skip:")
                
                # convert set to list to allow select by idx
                current_subs = list(self.sub_groups_registry[group1])
                for i, sub in enumerate(current_subs, 1):
                    print(f"{i}) {sub}")
                
                sg_choice = input("Enter sub-group name (or number): ")
                
                # Logic to handle both Number or Name input
                if sg_choice.strip() != "":
                    if sg_choice.isdigit(): # check if input is a number
                        idx = int(sg_choice) - 1
                        if 0 <= idx < len(current_subs):
                            sub_group_input = current_subs[idx] # select by index
                        else:
                            print("Invalid number. Assigned to main group only.")
                    elif sg_choice in current_subs:
                        sub_group_input = sg_choice # select by name
                    else:
                        print("Sub-group not founded. Assigned to main group only.")
            
            if sub_group_input:
                print(f"-> selected sub-group: {sub_group_input}")

        # get Age
        while True:
            try:
                age_input = int(input("enter age: "))
                if age_input > 0:
                    break
                else:
                    print("Age need to be positive!")
            except ValueError:
                print("Error: Please enter a valid number for age.")

        #create player obj
        new_player = Player(name1, age_input, group1, 0, sub_group=sub_group_input) 
        
        # add to the list
        self.players_list.append(new_player) 
        
        # success text
        if group1:
            full_group = f"{group1}/{sub_group_input}" if sub_group_input else group1
            print(f"success! Player '{name1}' added to group '{full_group}'.")
        else:
            print(f"success! Player '{name1}' added (No Group).")
        
    def delete_player(self):
        while True:
            del_player = input("Please enter the player you want to delete (press 1 to see list): ")
            
            if del_player == "1":
                print("\nAvailable players:")
                existing_names = set(player.name for player in self.players_list)# set prevent double
                for i, name in enumerate(existing_names, 1):# enumerate run the number
                    print(f"{i}) {name}")
                del_player = input("Enter player name to delete: ")
            
            player_found = False
            player_to_delete = None
            
            for player in self.players_list:
                if player.name == del_player:
                    player_found = True
                    player_to_delete = player
                    break
            
            if player_found:
                self.players_list.remove(player_to_delete)#the delete 
                print(f"Player '{del_player}' deleted successfully!")
                break
            else:
                print(f"Error: Player '{del_player}' doesn't exist. Try again.")
            
    def delete_group(self):
        while True:
            del_group = input("Please enter the group you want to delete (press 1 to see list): ")
            
            if del_group == "1":
                print("\nAvailable groups:")
                existing_groups = set(player.group for player in self.players_list)# set prevent double
                for i, group in enumerate(existing_groups, 1):# enumerate run the number
                    print(f"{i}) {group}")
                del_group = input("Enter group name to delete: ")
            
            group_found = False
            
            for player in self.players_list:
                if player.group == del_group:
                    player.group = None
                    player.sub_group = None # to clear the sub group
                    group_found = True
            
            if group_found:
                print(f"Group '{del_group}' cleared successfully! Players are now unassigned.")
                break
            else:
                print(f"Error: group '{del_group}' doesn't exist. Try again.")
    
    def add_group(self):
        #new Main Group or Sub-Group to the system
        while True:
            try:
                choise = int(input("press '1' for sub-group or '2' for main group>>>"))
                if choise in [1, 2]:
                    break
                print("Error: Invalid choice.")
            except ValueError:
                print("Error: Your input is invalid (not a number), try again.")
        #collect all names in the system to prevent duoble
        all_taken_nam = set(self.groups_registry)
        for subs in self.sub_groups_registry.values():
            all_taken_nam.update(subs)
        while True:
            if choise == 2:
                print("----- the existing group-----")
                for i, group in enumerate(self.groups_registry, 1):# enumerate run the number
                    print(f"{i}) {group}")
                new_group = input("Enter new Main Group name: ")
                #check all names 
                if new_group in self.groups_registry:
                    print(f"Error: Group '{new_group}' already exists.")
                    return
    
                # add to the memory
                self.groups_registry.add(new_group)
                self.sub_groups_registry[new_group] = set() # make space to the sub group
                print(f"Success! Group '{new_group}' added (currently empty).")      
                break    
        
            elif choise == 1:
                main_g = input("To which Main Group does this sub-group belong? ")
                if main_g not in self.groups_registry:
                    print(f"Error: main group '{main_g}' not found. Try again.")
                    continue
                sub_g = input("Enter the new Sub-group name: ")
                if sub_g in all_taken_nam:
                    print(f"Error: the name '{sub_g}' is already taken (group or sub-group).")
                    return

                #add to the dictionary
                if main_g not in self.sub_groups_registry:
                    self.sub_groups_registry[main_g] = set()
                self.sub_groups_registry[main_g].add(sub_g)
                print(f"Success! Sub-group '{sub_g}' added to '{main_g}'.")
                break
            
    def Player_Groups_Tree(self): 
        print('''=== Players & Groups Tree ===''')
        tree = {}               # The master Map: {Main Group: {Sub-Group: [Players]}}
        group_total = {}       # {Main Group: Total Points}
        sub_group_total = {}   # {(Main, Sub): Sub-Total Points}
        non_group = []          # players with no group

        for group_name in self.groups_registry:
            if group_name and group_name not in tree:
                tree[group_name] = {}
                group_total[group_name] = 0

        for p in self.players_list:
            if p.group:
                if p.group not in group_total: # if its the first time
                    group_total[p.group] = 0   # =0
                    tree[p.group] = {}          # open in tree that can be cotian a sub-group
                group_total[p.group] += p.score # add the player score to his team
                # sub-group
                s_group = p.sub_group # name or NONE
                
                if s_group not in tree[p.group]:
                    tree[p.group][s_group] = [] # check if in the first list if not appended
                
                
                if (p.group, s_group) not in sub_group_total:
                    sub_group_total[(p.group, s_group)] = 0 # check if there is score if not =0
                
                # add score
                sub_group_total[(p.group, s_group)] += p.score
                tree[p.group][s_group].append(f"{p.name} - {p.score} PTS")
            
            else:
                non_group.append(f"{p.name} - {p.score} PTS")
        if non_group:
            for p_info in non_group:
                print(f"  └── {p_info}")
        for main_g, sub_groups in tree.items():
            print(f"\n|--[Group] {main_g} (Total score: {group_total[main_g]} PTS)")
        
            for sub_g, players in sub_groups.items():
                # בדיקה אם תת הקבוצה היא None (שחקן ללא תת-קבוצה)
                if sub_g is not None:
                    sub_score = sub_group_total[(main_g, sub_g)]
                    print(f"  ├── Group: {sub_g} (Total score: {sub_score} PTS)")
                    adder = "  │    └── "
                else:
                    adder = "  └── "
                    
                for p_info in players:
                    print(f"{adder}{p_info}")

    def player_management_menu(self):
        while True:
            print('''
            ==============================
            =   PLAYER MANAGEMENT MENU   =
            ==============================
            
            1) Add Player
            2) Delete Player
            3) Add Group
            4) Delete Group
            5) View Players & Groups Tree
            6) Back to Main Menu
            ''')
            
            try:
                choice = int(input("Choose your option: "))
                
                if choice == 1:
                    self.add_player()
                elif choice == 2:
                    self.delete_player()
                elif choice == 3:
                    self.add_group()
                elif choice == 4:
                    self.delete_group()
                elif choice == 5:
                    self.Player_Groups_Tree()
                elif choice == 6:
                    print("Returning to Main Menu...")
                    break
                else:
                    print("Error: Number must be between 1 and 6. Try again.")
            except ValueError:
                print("Error: Your input is invalid, try again")
