from .monster import Monster

class Witch(Monster):
    def __init__(self):
        super().__init__('Morgana the Wise', 302)
        self.potion_type = 'Love Elixir'
    
    def print_info(self):
        super().print_info()
        print(f'   Favorite Potion: {self.potion_type}')