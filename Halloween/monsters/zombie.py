from .monster import Monster

class Zombie(Monster):
    def __init__(self):
        super().__init__('Rotten Rick', 95)
        self.decay_level = 'High'
    
    def print_info(self):
        super().print_info()
        print(f'   Decay Level: {self.decay_level}')