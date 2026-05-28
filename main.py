class Player:
    def __init__(self, name, health):
        self.name = name
        self.health = health 

    def display_name(self):
        print(f'{self.name} has 100 hp')
    def remain_hp(self, remain_hp):
        self.health -= remain_hp
        print(f'{self.name} now has got {self.health}')

d = Player('ivan', 100)
d.display_name()
d.remain_hp(50)       