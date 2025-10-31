class Monster:
    """Base class for all monsters."""
    def __init__(self, name='', age=0):
        self.name = name
        self.age = age
    
    def print_info(self):
        print('\n*** Monster Information ***')
        print(f'   Name: {self.name}')
        print(f'   Age: {self.age}')