from player import Player

class hall_of_fame():
    def hall_player_print(self, player_list):
        n_hall = len(player_list)
        for i in range(n_hall):# your code for sort eliens.
            max_idx = i
            for j in range(i + 1, n_hall):
                if player_list[j]._score > player_list[max_idx]._score:
                    max_idx = j
            
            # swap to create sorted
            player_list[i], player_list[max_idx] = player_list[max_idx], player_list[i]
        
        # print top 5 player
        print("--- Top 5 Players by point ---")
        for i in range(min(5, len(player_list))):
            p = player_list[i]
            print(f"{i+1}. {p._name} . . . . . . . . .  {p._score} PTS")

        group_scores = {}# create new list 
        for p in player_list:
            if p._group:# check if player have group
                if p._group not in group_scores:
                    group_scores[p._group] = 0#add to the dictionary
                group_scores[p._group] += p._score#add the score
        
        groups_list = []#craete new list to put inside the score and group
        for name, total_score in group_scores.items():
            groups_list.append([name, total_score])
            
        n_groups = len(groups_list)#how many group create
        for i in range(n_groups):# your code for sort eliens.
            max_idx = i
            for j in range(i + 1, n_groups):
                if groups_list[j][1] > groups_list[max_idx][1]:
                    max_idx = j
            groups_list[i], groups_list[max_idx] = groups_list[max_idx], groups_list[i]
            
        print("--- Top 5 Groups by point ---")
        for i in range(min(5, len(groups_list))):
            print(f"{i+1}. <<<{groups_list[i][0]}>>> . . . . . . . . {groups_list[i][1]} PTS")
