from Vehicle import Vehicle


class Helicopter(Vehicle):
    def __init__(self, length, top_speed, location, direction, acceleration):
        super().__init__(3, top_speed, location, direction)
        self._length = length
        self._acceleration = acceleration
        self._altitude = 0
        self._registration_number = ""
        self._owner = ""

    def get_acceleration(self):
        return self._acceleration

    def get_altitude(self):
        return self._altitude

    def get_registration_number(self):
        return self._registration_number

    def set_registration_number(self, number):
        self._registration_number = number

    def get_owner(self):
        return self._owner

    def set_owner(self, owner):
        self._owner = owner

    def accelerate(self):
        self._current_speed += self._acceleration * self._top_speed
        if self._current_speed > self._top_speed:
            self._current_speed = self._top_speed
        return self._current_speed

    def decelerate(self):
        self._current_speed -= self._acceleration * self._top_speed
        if self._current_speed < 0:
            self._current_speed = 0
        return self._current_speed

    def move(self):
        x, y = self._location
        speed = self._current_speed
        if self._direction == "NORTH":
            y += speed
        elif self._direction == "SOUTH":
            y -= speed
        elif self._direction == "EAST":
            x += speed
        else:
            x -= speed
        self._location = (x, y)
        return self._location

    def change_altitude(self, delta):
        self._altitude += delta
        if self._altitude < 0:
            self._altitude = 0
        self.move()
        return self._altitude

    def turn_left(self):
        self.move()
        super().turn_left()

    def turn_right(self):
        self.move()
        super().turn_right()

