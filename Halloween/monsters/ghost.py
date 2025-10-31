from .monster import Monster

class Ghost(Monster):
    def __init__(self):
        super().__init__('Phantom Fred', 150)
        self.haunting_place = 'Old Mansion'
    
    def print_info(self):
        super().print_info()
        print(f'   Haunting Place: {self.haunting_place}')