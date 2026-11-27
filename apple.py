class Apple(GameObject):
    def __init__(self, positions=None):
        super().__init__()
        self.randomize_position(positions)

    def draw(self):
        pass

    def randomize_position(self, positions=None):
        pass