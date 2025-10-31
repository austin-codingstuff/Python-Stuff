from .monster import Monster

class Vampire(Monster):
    def __init__(self):
        super().__init__('Vlad the Impaler', 480)
        self.blood_type = 'O-'
    
    def print_info(self):
        super().print_info()
        print(f'   Preferred Blood Type: {self.blood_type}')