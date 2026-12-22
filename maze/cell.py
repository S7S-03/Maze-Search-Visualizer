class Cell:


    def __init__(self, row: int, col: int):
        self.row = row
        self.col = col


        self.has_top_wall = True
        self.has_right_wall = True
        self.has_bottom_wall = True
        self.has_left_wall = True


        self.is_blocked = False


        self.visited = False

    def open_all_walls(self):

        self.has_top_wall = False
        self.has_right_wall = False
        self.has_bottom_wall = False
        self.has_left_wall = False

    def close_all_walls(self):

        self.has_top_wall = True
        self.has_right_wall = True
        self.has_bottom_wall = True
        self.has_left_wall = True
