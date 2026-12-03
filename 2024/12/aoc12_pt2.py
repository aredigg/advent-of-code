class PlantMap:
    def __init__(self, map):
        self._map = map
        self._x_limit = len(self._map[0])
        self._y_limit = len(self._map)
        self._plant_index_dict = {}
        self._index = 0
        self._index_map = [[-1 for x in range(self._x_limit)] for y in range(self._y_limit)]
        self._fence_map = [[0 for x in range(self._x_limit)] for y in range(self._y_limit)]
        self._plant_index_flood_dict = {}
        self._index_flood = 0
        self._index_flood_map = [[-1 for x in range(self._x_limit)] for y in range(self._y_limit)]
        self._convert_plant_to_index()
        self._plant_index_walls_dict = {}

    def _get_plot(self, x, y):
        if 0 <= x < self._x_limit and 0 <= y < self._y_limit:
            return self._map[y][x]
        return None

    def _get_idx(self, x, y):
        if 0 <= x < self._x_limit and 0 <= y < self._y_limit:
            return self._index_map[y][x]
        return -1

    def _get_fences(self, x, y):
        if 0 <= x < self._x_limit and 0 <= y < self._y_limit:
            return self._fence_map[y][x]
        return 0

    def _set_idx(self, x, y, index):
        if 0 <= x < self._x_limit and 0 <= y < self._y_limit:
            self._index_map[y][x] = index

    def _is_neighbor_plant(self, x, y, plant):
        if  self._get_plot(x+1, y) == plant or \
            self._get_plot(x, y+1) == plant or \
            self._get_plot(x, y-1) == plant or \
            self._get_plot(x-1, y) == plant:
                return True
        return False

    def _get_neigbor_index(self, x, y, plant):
        if  self._get_plot(x, y-1) == plant: return self._get_idx(x, y-1)
        if  self._get_plot(x-1, y) == plant: return self._get_idx(x, y+1)
        if  self._get_plot(x+1, y) == plant: return self._get_idx(x-1, y)
        if  self._get_plot(x, y+1) == plant: return self._get_idx(x+1, y)
        return -1

    def _is_neighbor_index(self, x, y, index):
        if  self._get_idx(x, y-1) == index or \
            self._get_idx(x, y+1) == index or \
            self._get_idx(x-1, y) == index or \
            self._get_idx(x+1, y) == index:
                return True
        return False

    def _has_previous(self, x, y, plant):
        if  self._get_plot(x, y-1) == plant or self._get_plot(x-1, y) == plant:
            return True
        return False

    def _previous_index(self, x, y, plant):
        if  self._get_plot(x, y-1) == plant and self._get_idx(x, y-1) >= 0:
            return self._get_idx(x, y-1)
        if  self._get_plot(x-1, y) == plant and self._get_idx(x-1, y) >= 0:
            return self._get_idx(x-1, y)
        return -1

    def _lookahead_index(self, x, y, plant):
        for ix in range(x+1, self._x_limit):
            if self._get_plot(ix-1, y) == plant:
                if self._get_plot(ix, y) == plant and self._get_plot(ix, y-1) == plant:
                        return self._get_idx(ix, y-1)
            else:
                break
        return -1

    def _get_new_index(self, x, y, plant):
        index = -1
        if self._has_previous(x, y, plant):
            index = self._previous_index(x, y, plant)
        if index < 0:
            index = self._lookahead_index(x, y, plant)
        if index < 0:
            index = self._index
            self._plant_index_dict[index] = plant
            self._index += 1
        return index

    def _count_fences(self, x, y):
        counter = 4
        plant = self._get_plot(x, y)
        if self._get_plot(x, y-1) == plant: counter -= 1
        if self._get_plot(x-1, y) == plant: counter -= 1
        if self._get_plot(x, y+1) == plant: counter -= 1
        if self._get_plot(x+1, y) == plant: counter -= 1
        return counter

    def _flood_fill(self, sx, sy, plant, target_index):
        directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]
        boundary = []
        stack = [(sx, sy)]
        while stack:
            x, y = stack.pop()
            if self._index_flood_map[y][x] >= 0:
                continue
            self._index_flood_map[y][x] = target_index
            for dx, dy in directions:
                nx, ny = x+dx, y+dy
                if 0 <= nx < self._x_limit and 0 <= ny < self._y_limit:
                    if self._index_flood_map[ny][nx] < 0 and self._map[ny][nx] == plant:
                        stack.append((nx, ny))

    def _flood_fill_index(self):
        self._index_flood = 0
        for y, row in enumerate(self._map):
            for x, plant in enumerate(row):
                if (self._index_flood_map[y][x] < 0):
                    self._flood_fill(x, y, plant, self._index_flood)
                    self._plant_index_flood_dict[self._index_flood] = plant
                    self._index_flood += 1

    def _convert_plant_to_index(self):
        self._flood_fill_index()
        for y, row in enumerate(self._map):
            for x, plant in enumerate(row):
                self._index_map[y][x] = self._get_new_index(x, y, plant)
                self._fence_map[y][x] = self._count_fences(x, y)

    def _traverse_find_walls(self):
        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)] # clockwise directions right, down, left, up
        diagonals = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
        for index in self._plant_index_flood_dict:
            #visited_map = [[False for x in range(self._x_limit)] for y in range(self._y_limit)]
            #current_map = [[-1 for x in range(self._x_limit)] for y in range(self._y_limit)]
            fence_map = [[' ' for x in range(self._x_limit*3+3)] for y in range(self._y_limit*3+3)]
            plant = self._plant_index_flood_dict[index]
            """
            for y, row in enumerate(self._index_flood_map):
                for x, plot in enumerate(row):
                    if plot == index:
                        fence_map[y+1][x+1] = plant
            for y, row in enumerate(fence_map):
                for x, plot in enumerate(row):
                    if plot == plant:
                        for dx, dy in directions:
                            nx, ny = x+dx, y+dy
                            if fence_map[ny][nx] != plant:
                                if nx == x: # horizontal fence
                                    if fence_map[ny][nx] == '|':
                                        fence_map[ny][nx] = '+'
                                    else:
                                        fence_map[ny][nx] = '-'
                                    # endcap top
                                    if fence_map[ny][nx-1] == ' ':
                                        fence_map[ny][nx-1] = '+'
                                    if fence_map[ny][nx+1] == ' ':
                                        fence_map[ny][nx+1] = '+'
                                else:
                                    if fence_map[ny][nx] == '-':
                                        fence_map[ny][nx] = '+'
                                    else:
                                        fence_map[ny][nx] = '|'
                                        """
            # alt 2
            for y, row in enumerate(self._index_flood_map):
                for x, plot in enumerate(row):
                    if plot == index:
                        fence_map[y*3+1][x*3+1] = plant
            for y, row in enumerate(fence_map):
                for x, plot in enumerate(row):
                    if plot == plant:
                        dc = 0
                        for dx, dy in directions:
                            nx, ny = x+(dx*3), y+(dy*3)
                            if fence_map[ny][nx] != plant:
                                nx, ny = x+dx, y+dy
                                if nx == x: # horizontal fence
                                    if fence_map[ny][nx] == '|':
                                        fence_map[ny][nx] = '+'
                                    else:
                                        fence_map[ny][nx] = '-'
                                else:
                                    if fence_map[ny][nx] == '-':
                                        fence_map[ny][nx] = '+'
                                    else:
                                        fence_map[ny][nx] = '|'
                            else:
                                dc += 1
                        # corner caps
                        cr, ct = 0, 0
                        for dx, dy in directions:
                            nx, ny = x+dx, y+dy
                            if fence_map[ny][nx] == '|':
                                cr += dx
                            if fence_map[ny][nx] == '-':
                                ct += dy
                        if cr != 0 and ct != 0:
                            fence_map[y+ct][x+cr] = '+'
                        # single caps
                        sr, st = 0, 0
                        for dx, dy in directions:
                            nx, ny = x+dx, y+dy
                            if fence_map[ny][nx] == '|':
                                sr += abs(dx)
                            if fence_map[ny][nx] == '-':
                                st += abs(dy)
                        if sr == 2 and st == 1:
                            fence_map[y+ct][x+1] = '+'
                            fence_map[y+ct][x-1] = '+'
                        elif sr == 1 and st == 2:
                            fence_map[y+1][x+cr] = '+'
                            fence_map[y-1][x+cr] = '+'
                        elif sr == 2 and st == 2:
                            fence_map[y+1][x+1] = '+'
                            fence_map[y+1][x-1] = '+'
                            fence_map[y-1][x+1] = '+'
                            fence_map[y-1][x-1] = '+'
                        # inner corners
                        dr, dt = 0, 0
                        if dc >= 2:
                            for dx, dy in diagonals:
                                nx, ny = x+(dx*3), y+(dy*3)
                                if fence_map[ny][nx] != plant:
                                    if fence_map[y][nx] == plant and fence_map[ny][x] == plant:
                                        fence_map[y+dy][x+dx] = '+'

            # start traversing from these
            """
            sx, sy = None, None
            for y, row in enumerate(self._index_flood_map):
                for x, plot in enumerate(row):
                    if plot == index and self._fence_map[y][x] >= 0:
                        print(index, end='')
                        fy = y*2
                        py = fy+1
                        fx = x*2
                        py = fx+1
                        fence_map[y+1][x+1] = index
                        for dx, dy in directions:
                            nx, ny = x+dx+1, y+dy+1
                            if self._index_flood_map[ny-1][nx-1] != index:
                            if not (0 <= nx < self._x_limit):
                                if nx == 0:
                                    if fence_map[ny+1][0] == ' ': fence_map[ny+1][0] = '|' # left edge
                                    if fence_map[ny][0] == ' ': fence_map[ny][0] = '+'
                                    if fence_map[ny+2][0] == ' ': fence_map[ny+2][0] = '+'
                                else:
                                    if fence_map[ny+1][self._x_limit] == ' ': fence_map[ny+1][self._x_limit] = '|' # right edge
                                    if fence_map[ny][self._x_limit] == ' ': fence_map[ny][self._x_limit] = '+'
                                    if fence_map[ny+2][self._x_limit] == ' ': fence_map[ny+2][self._x_limit] = '+'
                            elif not (0 <= ny < self._y_limit):
                                if ny == 0:
                                    if fence_map[0][nx+1] == ' ': fence_map[0][nx+1] = '-' # top edge
                                    if fence_map[0][nx] == ' ': fence_map[0][nx] = '+'
                                    if fence_map[0][nx+2] == ' ': fence_map[0][nx+2] = '+'
                                else:
                                    if fence_map[self._y_limit][nx+1] == ' ': fence_map[self._y_limit][nx+1] = '-' # bottom edge
                                    if fence_map[self._y_limit][nx] == ' ': fence_map[self._y_limit][nx] = '+'
                                    if fence_map[self._y_limit][nx+2] == ' ': fence_map[self._y_limit][nx+2] = '+'
                            else:
                                if self._index_flood_map[ny][nx] != index:
                                    if nx == x: # horizontal fence
                                        if fence_map[ny+1][nx] == ' ':
                                            fence_map[ny+1][nx] = '+'
                                        elif fence_map[ny+1][nx+2] == ' ':
                                            fence_map[ny+1][nx+2] = '+'
                                        if fence_map[ny+1][nx+1] == '|':
                                            fence_map[ny+1][nx+1] = '+'
                                        else: #if fence_map[ny+1][nx+1] == ' ':
                                            fence_map[ny+1][nx+1] = '-'
                                    else:
                                        if fence_map[ny][nx+1] == ' ':
                                            fence_map[ny][nx+1] = '+'
                                        elif fence_map[ny+2][nx+1] == ' ':
                                            fence_map[ny+2][nx+1] = '+'
                                        if fence_map[ny+1][nx+1] == '-':
                                            fence_map[ny+1][nx+1] = '+'
                                        else: # fence_map[ny+1][nx+1] == ' ':
                                            fence_map[ny+1][nx+1] = '|'
                            """

                        # current_map[y][x] = index
                        # if self._fence_map[y][x] > 1 and (sx, sy) == (None, None):
                        #     sx, sy = x, y
                        # else:
                        # print(' ', end='')
                # print()
            counter = 0
            for row in fence_map:
                for col in row:
                    if col == '+': counter += 1
                    # print(col, end='')
                # print()
            # print(counter)
            self._plant_index_walls_dict[index] = counter

    """
    def _do_not_use(self):
            if sx is None or sy is None:
                continue
            counter = 0
            current_direction = 0
            x, y = sx, sy
            print(index, sx, sy, self._fence_map[y][x])
            while True:
                visited_map[y][x] = True
                next_found = False
                for i in range(4):
                    next_direction = (current_direction+i)%4
                    dx, dy = directions[next_direction]
                    nx, ny = x+dx, y+dy
                    if 0 <= nx < self._x_limit and 0 <= ny < self._y_limit:
                        if current_map[ny][nx] == index and not visited_map[ny][nx]:
                            print(nx, ny, current_direction)
                            x, y = nx, ny
                            current_direction = next_direction
                            counter += 1
                            next_found = True
                            break
                if (x, y) == (sx, sy) and not next_found:
                    break
            self._plant_index_walls_dict[index] = counter
            print(counter)
    """

    def print_index_map(self):
        for row in self._index_map:
            for index in row:
                print(f"{index:3} ", end='')
            print()

    def print_index_flood_map(self):
        for row in self._index_flood_map:
            for index in row:
                print(f"{index:2} ", end='')
            print()

    def print_plant_map(self):
        for row in self._map:
            for index in row:
                print(f"{index:1}", end='')
            print()

    def print_fence_map(self):
        for row in self._fence_map:
            for index in row:
                print(f"{index:1}", end='')
            print()

    def print_area_count(self):
        area_dict = {}
        for row in self._index_map:
            for index in row:
                if index in area_dict:
                    area_dict[index] += 1
                else:
                    area_dict[index] = 1
        print(self._plant_index_dict)
        print(area_dict)

    def print_fence_count(self):
        fence_dict = {}
        for y, row in enumerate(self._index_map):
            for x, index in enumerate(row):
                if index in fence_dict:
                    fence_dict[index] += self._get_fences(x,y)
                else:
                    fence_dict[index] = self._get_fences(x,y)
        print(fence_dict)

    def calculate_print_price(self):
        area_dict = {}
        fence_dict = {}
        for y, row in enumerate(self._index_map):
            for x, index in enumerate(row):
                if index in fence_dict:
                    fence_dict[index] += self._get_fences(x,y)
                else:
                    fence_dict[index] = self._get_fences(x,y)
                if index in area_dict:
                    area_dict[index] += 1
                else:
                    area_dict[index] = 1
        total_sum = 0
        for index in self._plant_index_dict:
            sum = area_dict[index] * fence_dict[index]
            total_sum += sum
            # print(f"A region of {self._plant_index_dict[index]} plants with price {area_dict[index]} * {fence_dict[index]} = {sum}")
        print(f"So, it has a total price of {total_sum}.")

    def calculate_print_price_flood(self):
        area_dict = {}
        fence_dict = {}
        for y, row in enumerate(self._index_flood_map):
            for x, index in enumerate(row):
                if index in fence_dict:
                    fence_dict[index] += self._get_fences(x,y)
                else:
                    fence_dict[index] = self._get_fences(x,y)
                if index in area_dict:
                    area_dict[index] += 1
                else:
                    area_dict[index] = 1
        total_sum = 0
        for index in self._plant_index_flood_dict:
            sum = area_dict[index] * fence_dict[index]
            total_sum += sum
            print(f"A region of {self._plant_index_flood_dict[index]} plants with price {area_dict[index]} * {fence_dict[index]} = {sum}")
        print(f"So, it has a total price of {total_sum}.")

    def print_walls_fence_count(self):
        for index in self._plant_index_flood_dict:
            print(" -- Index", index)
            for y, row in enumerate(self._index_flood_map):
                for x, plot in enumerate(row):
                    if plot == index:
                        print(f"{self._fence_map[y][x]}", end='')
                    else:
                        print(' ', end='')
                print()

        fence_dict = {}
        for y, row in enumerate(self._index_map):
            for x, index in enumerate(row):
                if index in fence_dict:
                    fence_dict[index] += self._get_fences(x,y)
                else:
                    fence_dict[index] = self._get_fences(x,y)
        print(fence_dict)

    def print_walls(self):
        self._traverse_find_walls()
        # print(self._plant_index_walls_dict)
        area_dict = {}
        for y, row in enumerate(self._index_flood_map):
            for x, index in enumerate(row):
                if index in area_dict:
                    area_dict[index] += 1
                else:
                    area_dict[index] = 1
        total_sum = 0
        for index in self._plant_index_flood_dict:
            sum = area_dict[index] * self._plant_index_walls_dict[index]
            total_sum += sum
            # print(f"A region of {self._plant_index_flood_dict[index]} plants with price {area_dict[index]} * {self._plant_index_walls_dict[index]} = {sum}")
        print(f"So, it has a total price of {total_sum}.")

with open('aoc12.text', 'r') as aoc_file:
    plant_map = PlantMap([list(line.rstrip()) for line in aoc_file])
    # plant_map.print_plant_map()
    # plant_map.print_fence_map()
    # plant_map.print_index_flood_map()
    # plant_map.print_area_count()
    # plant_map.print_fence_count()
    # plant_map.calculate_print_price()
    # plant_map.calculate_print_price_flood()
    # plant_map.print_walls_fence_count()
    plant_map.print_walls()
