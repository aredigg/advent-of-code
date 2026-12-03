import copy

class LabMap:
    def __init__(self, file_object) -> None:
        self._VISIT_TRACK = 'X'
        self._OBSTRUCTION = '#'
        self._map = [list(line.rstrip()) for line in file_object]
        self._orig_map = copy.deepcopy(self._map)
        self._bounds_right = len(self._map[0])
        self._bounds_bottom = len(self._map)
        self._iterator_x = -1
        self._iterator_y = 0

    def _remap(self):
        self._map = copy.deepcopy(self._orig_map)

    def add_obstruction(self, x, y):
        self._remap()
        self._map[y][x] = self._OBSTRUCTION

    def _pos(self, x, y):
        if x < 0: x = 0
        if x >= self._bounds_right: x = self._bounds_right-1
        if y < 0: y = 0
        if y >= self._bounds_bottom: y = self._bounds_bottom-1
        return self._map[y][x]

    def next(self):
        if self.within(self._iterator_x+1, self._iterator_y):
            self._iterator_x += 1
        elif self.within(0, self._iterator_y+1):
            print(self._iterator_y, self._bounds_bottom)
            self._iterator_x = 0
            self._iterator_y += 1
        else:
            return False
        # print(self._iterator_x, self._iterator_y)
        self.add_obstruction(self._iterator_x, self._iterator_y)
        return True

    def within(self, x, y):
        if 0 <= x < self._bounds_right and 0 <= y < self._bounds_bottom:
            return True
        return False

    def obstruction(self, x, y):
        if self._pos(x, y) == self._OBSTRUCTION:
            return True
        return False

    def find(self, c):
        for y in range(len(self._map)):
            for x in range(len(self._map[0])):
                if self._map[y][x] == c:
                    return True, x, y
        return False, -1, -1

    def visited(self, x, y):
        if self._iterator_x < 0:
            self._map[y][x] = self._VISIT_TRACK
        else:
            if self._map[y][x] in "123456789":
                count = int(self._map[y][x])
                if count >= 9:
                    return True
                count += 1
                self._map[y][x] = str(count)[0]
            else:
                self._map[y][x] = '1'
#        if self._pos(x, y) == '.':
#            self._map[y][x] = self._VISIT_TRACK
        return False

    def visited_loop(self, x, y):
        return self.visited(x, y)

    def count_visited(self):
        counter = 0
        for y in range(len(self._map)):
            for x in range(len(self._map[0])):
                if self._map[y][x] == self._VISIT_TRACK:
                    counter += 1
        return counter

    def print(self):
        for y in range(len(self._map)):
            for x in range(len(self._map[0])):
                print(self._map[y][x], end='')
            print()

class Guard:
    def __init__(self, map) -> None:
        self._dir = 0
        self._map = map
        self._inside, self._x, self._y = self._map.find('^')
        self._looping = False
        # ^ > v <

    def reset(self):
        self._dir = 0
        self._inside, self._x, self._y = self._map.find('^')
        self._looping = False

    def _set_pos(self, x, y):
        self._x = x
        self._y = y

    def _next_dir(self):
        self._dir += 1
        if self._dir > 3:
            self._dir = 0

    def inside(self):
        return self._inside

    def looping(self):
        return self._looping

    def move(self):
        move_x = self._x
        move_y = self._y
        if self._dir == 0:  # up
            move_x = self._x
            move_y = self._y-1
        if self._dir == 1:  # right
            move_x = self._x+1
            move_y = self._y
        if self._dir == 2:  # down
            move_x = self._x
            move_y = self._y+1
        if self._dir == 3:  # left
            move_x = self._x-1
            move_y = self._y
        if self._map.within(move_x, move_y):
            if self._map.obstruction(move_x, move_y):
                self._next_dir()
            else:
                # print(f"({self._x},{self._y})->({move_x},{move_y})")
                # self._map.visited(self._x, self._y)
                if self._map.visited_loop(self._x, self._y) != True:
                    self._set_pos(move_x, move_y)
                else:
                    self._looping = True
        else:
            self._map.visited(self._x, self._y)
            self._inside = False

with open('aoc06.text', 'r') as aoc_file:
    lab_map = LabMap(aoc_file)
    looping_maps = 0
    # find guard (x, y, direction) 0-up, 1-right, 2-down, 3-left
    guard = Guard(lab_map)
    while lab_map.next():
        guard.reset()
        # trace guard path
        while guard.inside() and (guard.looping() == False):
            guard.move()
        if guard.looping():
            # lab_map.print()
            looping_maps += 1
        else:
            pass
            # print(lab_map.count_visited())
            # lab_map.print()
    print(looping_maps)
