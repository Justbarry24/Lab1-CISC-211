from Vehicle import Vehicle


class Skateboard(Vehicle):
    def __init__(self, top_speed, location, direction):
        super().__init__(3, top_speed, location, direction)

    def accelerate(self):
        if self.get_current_speed() == 0:
            self._current_speed = 0.5 * self.get_top_speed()
        else:
            self._current_speed = self.get_top_speed()
        return self._current_speed

    def decelerate(self):
        self._current_speed = 0
        return self._current_speed

    def move(self):
        x, y = self._location
        speed = self.get_current_speed()
        if self._direction == "NORTH":
            y += speed
        elif self._direction == "SOUTH":
            y -= speed
        elif self._direction == "EAST":
            x += speed
        elif self._direction == "WEST":
            x -= speed
        self._location = (x, y)
        return self._location

