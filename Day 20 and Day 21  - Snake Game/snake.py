from turtle import Turtle

positions = [(0, 0), (-20, 0), (-40, 0)]
move_distance = 20
up = 90
down = 270
right = 0
left = 180


class Snake:
    def __init__(self):
        self.segments = []
        self.create_snake()
        self.can_turn = True

    def create_snake(self):
        for position in positions:
            self.add_segment(position)

    def add_segment(self, position):
        new_segment = Turtle("square")
        new_segment.color("white")
        new_segment.penup()
        new_segment.goto(position)
        self.segments.append(new_segment)

    def extend(self):
        self.add_segment(self.segments[-1].position())

    def move(self):
        for seg_num in range(len(self.segments) - 1, 0, -1):
            new_x = self.segments[seg_num - 1].xcor()
            new_y = self.segments[seg_num - 1].ycor()
            self.segments[seg_num].goto(new_x, new_y)
        self.segments[0].forward(move_distance)
        self.can_turn = True

    def right(self):
        if self.segments[0].heading() != left and self.can_turn:
            self.segments[0].setheading(right)
            self.can_turn = False

    def up(self):
        if self.segments[0].heading() != down and self.can_turn:
            self.segments[0].setheading(up)
            self.can_turn = False

    def left(self):
        if self.segments[0].heading() != right and self.can_turn:
            self.segments[0].setheading(left)
            self.can_turn = False

    def down(self):
        if self.segments[0].heading() != up and self.can_turn:
            self.segments[0].setheading(down)
            self.can_turn = False
