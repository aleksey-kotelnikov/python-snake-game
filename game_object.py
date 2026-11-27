class GameObject:
    def __init__(self, body_color=None):
        self.position = None
        self.body_color = body_color

    def draw_cell(self, position, color=None, draw_border=True):
        pass

    def draw(self):
        pass