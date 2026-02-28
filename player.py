class Player:
    def __init__(self, name, age, group, score, sub_group=None):# i add 'none' because optional
        self.name = name    
        self.age = age   
        self.group = group
        self.sub_group = sub_group
        self.score = score
    
    def __str__(self):
        return f"Name: {self.name}, Age: {self.age}, Group: {self.group}, Score: {self.score}"
