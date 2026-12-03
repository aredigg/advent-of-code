from PIL import Image
import os

class Robot:
    def __init__(self, note_line, room_config) -> None:
        self._p = (-1,-1)
        self._v = (0,0)
        self._room = room_config
        parameters = note_line.strip().split()
        for parameter in parameters:
            ptype = parameter[:1].strip()
            pvalue = parameter[2:].strip().split(',')
            if ptype == 'p':
                self._p = (int(pvalue[0]), int(pvalue[1]))
            if ptype == 'v':
                self._v = (int(pvalue[0]), int(pvalue[1]))
        # print(self._p, self._v)

    def move(self):
        x, y = self._p
        dx, dy = self._v
        rx, ry = self._room
        nx = (x+dx)%rx
        ny = (y+dy)%ry
        self._p = (nx, ny)
        return x, y

    def get_position(self):
        return self._p

    def get_room(self):
        return self._room

def print_robots(robots, quadrants=False):
    rx, ry = robots[0].get_room()
    qx, qy = rx >> 1, ry >> 1
    room = [['.' for x in range(rx)] for y in range(ry)]
    if quadrants:
        for x in range(rx):
            room[qy][x] = ' '
        for y in range(ry):
            room[y][qx] = ' '
    for robot in robots:
        x, y = robot.get_position()
        if room[y][x] == '.':
            room[y][x] = '1'
        elif room[y][x] in '0123456789':
            room[y][x] = str(int(room[y][x])+1)
    count = 0
    for row in room:
        for col in row:
            if col in '0123456789':
                count += int(col)
            print(col, end='')
        print()
    print(f"Robots = {count}")
    if quadrants:
        # 1st quadrant UL
        q1 = 0
        for x in range(0,qx):
            for y in range(0,qy):
                if room[y][x] in '0123456789':
                    q1 += int(room[y][x])
        # 2nd quadrant UR
        q2 = 0
        for x in range(qx, rx):
            for y in range(0,qy):
                if room[y][x] in '0123456789':
                    q2 += int(room[y][x])
        # 3rd quadrant BL
        q3 = 0
        for x in range(0,qx):
            for y in range(qy, ry):
                if room[y][x] in '0123456789':
                    q3 += int(room[y][x])

        # 4th quadrant UL
        q4 = 0
        for x in range(qx, rx):
            for y in range(qy, ry):
                if room[y][x] in '0123456789':
                    q4 += int(room[y][x])
        safety_factor = q1*q2*q3*q4
        print(f"Safety factor: {safety_factor}")

def move_robots_seconds(robots, seconds):
    for _ in range(seconds):
        for robot in robots:
            robot.move()

def create_image(room, step):
    h = len(room)
    w = len(room[0])
    image = Image.new('1', (w, h), 1)
    pixels = image.load()
    if pixels:
        for y, row in enumerate(room):
            for x, c in enumerate(row):
                if c == '.':
                    pixels[x, y] = 1
                else:
                    pixels[x, y] = 0
        image.save(f"aoc14_{step:05}.png")

def move_robots_stepper(robots, step):
    rx, ry = robots[0].get_room()
    room = [['.' for x in range(rx)] for y in range(ry)]
    for robot in robots:
        x, y = robot.move()
        # room[y][x] = '.'
        x, y = robot.get_position()
        room[y][x] = 'X'
    create_image(room, step)
    # print('\033[2J\033[H')
    # for row in room:
    #    for col in row:
    #        print(col, end='')
    #    print()

with open('aoc14.text', 'r') as aoc_file:
    robot_list = aoc_file.readlines()
    robots = []
    # config = (11, 7) # aoc14-test.text
    config = (101, 103) # aoc14.text
    seconds = 100
    for line in robot_list:
        robot = Robot(line, config)
        robots.append(robot)
    # print_robots(robots)
    # print()
    # move_robots_seconds(robots, seconds)
    # print_robots(robots)
    # print()
    # print_robots(robots, True)
    step = 0
    while not input():
        move_robots_stepper(robots, step)
        step += 1
        print(f"Step {step} {os.getcwd()}")
