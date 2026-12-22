COLORS = {
    "empty": "#FFFFFF",
    "wall": "#0F172A",
    "start": "#22C55E",
    "goal": "#EF4444",
    "explored": "#93C5FD",
    "path": "#FACC15",
    "grid_line": "#E2E8F0",
}


class Point:


    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y


class Line:


    def __init__(self, point1: Point, point2: Point):
        self.point1 = point1
        self.point2 = point2

    def draw(self, canvas, color: str, width: int = 2):
        canvas.create_line(
            self.point1.x,
            self.point1.y,
            self.point2.x,
            self.point2.y,
            fill=color,
            width=width,
        )
