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
            # print(f"A region of {self._plant_index_flood_dict[index]} plants with price {area_dict[index]} * {fence_dict[index]} = {sum}")
        print(f"So, it has a total price of {total_sum}.")

with open('aoc12.text', 'r') as aoc_file:
    plant_map = PlantMap([list(line.rstrip()) for line in aoc_file])
    # plant_map.print_plant_map()
    # plant_map.print_fence_map()
    # plant_map.print_index_flood_map()
    # plant_map.print_area_count()
    # plant_map.print_fence_count()
    plant_map.calculate_print_price()
    plant_map.calculate_print_price_flood()
