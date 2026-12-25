class Graph:
    def __init__(self):
        self.graph = {}
        self.heuristic = {}

    # Add a connection between two cities
    def add_edge(self, u, v, cost):
        if u not in self.graph:
            self.graph[u] = []

        if v not in self.graph:
            self.graph[v] = []

        # Map roads are bidirectional
        self.graph[u].append((v, cost))
        self.graph[v].append((u, cost))

    # Greedy Best First Search
    def Greedy(self, start, goal):
        open_list = [start]
        visited = []
        path = {start: [start]} #Start se path maintain karta hai

        while open_list:
            # Select city with lowest heuristic value
            current = min(open_list, key=lambda n: self.heuristic[n])
            open_list.remove(current)

            print("Visiting:", current)

            if current == goal:
                print("Goal found!")
                print("Path:", " -> ".join(path[current]))
                return

            visited.append(current)

            for neighbour, cost in self.graph[current]:
                if neighbour not in visited and neighbour not in open_list:
                    open_list.append(neighbour)
                    path[neighbour] = path[current] + [neighbour]

        print("Goal not found!")

    # A* Search
    def AStar(self, start, goal):
        open_list = [start]
        visited = []

        # Store actual cost and path
        g_cost = {start: 0}
        path = {start: [start]}

        while open_list:
            # Select city with lowest f(n) = g(n) + h(n)
            current = min(
                open_list,
                key=lambda n: g_cost[n] + self.heuristic[n]
            )

            open_list.remove(current)

            print("Visiting:", current)

            if current == goal:
                print("Goal found!")
                print("Path:", " -> ".join(path[current]))
                print("Total Cost:", g_cost[current])
                return

            visited.append(current)

            for neighbour, cost in self.graph[current]:

                new_cost = g_cost[current] + cost

                if neighbour in visited:
                    continue

                if neighbour not in g_cost or new_cost < g_cost[neighbour]:

                    g_cost[neighbour] = new_cost
                    path[neighbour] = path[current] + [neighbour]

                    if neighbour not in open_list:
                        open_list.append(neighbour)

        print("Goal not found!")


# Create graph
g = Graph()

# Add roads and their distances
g.add_edge("Arad", "Zerind", 75)
g.add_edge("Arad", "Sibiu", 140)
g.add_edge("Arad", "Timisoara", 118)
g.add_edge("Zerind", "Oradea", 71)
g.add_edge("Oradea", "Sibiu", 151)
g.add_edge("Sibiu", "Fagaras", 99)
g.add_edge("Sibiu", "Rimnicu Vilcea", 80)
g.add_edge("Timisoara", "Lugoj", 111)
g.add_edge("Lugoj", "Mehadia", 70)
g.add_edge("Mehadia", "Drobeta", 75)
g.add_edge("Drobeta", "Craiova", 120)
g.add_edge("Craiova", "Rimnicu Vilcea", 146)
g.add_edge("Craiova", "Pitesti", 138)
g.add_edge("Rimnicu Vilcea", "Pitesti", 97)
g.add_edge("Fagaras", "Bucharest", 211)
g.add_edge("Pitesti", "Bucharest", 101)
g.add_edge("Bucharest", "Giurgiu", 90)
g.add_edge("Bucharest", "Urziceni", 85)
g.add_edge("Urziceni", "Hirsova", 98)
g.add_edge("Hirsova", "Eforie", 86)
g.add_edge("Urziceni", "Vaslui", 142)
g.add_edge("Vaslui", "Iasi", 92)
g.add_edge("Iasi", "Neamt", 87)

# Heuristic values from the lab map
g.heuristic = {
    "Arad": 366,
    "Bucharest": 0,
    "Craiova": 160,
    "Drobeta": 242,
    "Eforie": 161,
    "Fagaras": 176,
    "Giurgiu": 77,
    "Hirsova": 151,
    "Iasi": 226,
    "Lugoj": 244,
    "Mehadia": 241,
    "Neamt": 234,
    "Oradea": 380,
    "Pitesti": 100,
    "Rimnicu Vilcea": 193,
    "Sibiu": 253,
    "Timisoara": 329,
    "Urziceni": 80,
    "Vaslui": 199,
    "Zerind": 374
}

print("GREEDY BEST FIRST SEARCH")
g.Greedy("Arad", "Bucharest")

print("\nA* SEARCH")
g.AStar("Arad", "Bucharest")





class Puzzle:
    def __init__(self):
        self.start = None
        self.goal = None

    # Add start and goal states
    def add_state(self, start, goal):
        self.start = start
        self.goal = goal

    # Count misplaced tiles
    def heuristic(self, state):
        count = 0

        for i in range(9):
            if state[i] != 0 and state[i] != self.goal[i]:
                count += 1

        return count

    # Empty space move karke new states banana
    def get_neighbours(self, state):
        neighbours = []
        empty = state.index(0)

        # Possible movements
        moves = []

        if empty >= 3:
            moves.append(-3)  # Up

        if empty <= 5:
            moves.append(3)   # Down

        if empty % 3 != 0:
            moves.append(-1)  # Left

        if empty % 3 != 2:
            moves.append(1)   # Right

        # Generate new states
        for move in moves:
            new_state = list(state)

            new_position = empty + move

            new_state[empty], new_state[new_position] = (
                new_state[new_position], new_state[empty]
            )

            neighbours.append(tuple(new_state))

        return neighbours


    # A* Search
    def AStar(self):
        open_list = [self.start]
        close_list = []

        g_cost = {self.start: 0}
        paths = {self.start: [self.start]}

        while open_list:

            current = min(
                open_list,
                key=lambda s: g_cost[s] + self.heuristic(s)
            )

            open_list.remove(current)

            print("\nCurrent State:")
            self.display(current)

            if current == self.goal:
                print("\nGoal Found!")
                print("Solution Path:")

                for state in paths[current]:
                    self.display(state)

                print("Total Moves:", g_cost[current])
                return

            close_list.append(current)

            for neighbour in self.get_neighbours(current):

                new_cost = g_cost[current] + 1

                if neighbour in close_list:
                    continue

                if neighbour not in g_cost or new_cost < g_cost[neighbour]:

                    g_cost[neighbour] = new_cost
                    paths[neighbour] = paths[current] + [neighbour]

                    if neighbour not in open_list:
                        open_list.append(neighbour)

        print("Goal not found!")

    # Display puzzle
    def display(self, state):
        for i in range(0, 9, 3):
            print(state[i:i+3])


# Create puzzle object
p = Puzzle()

# Add start and goal states
p.add_state(
    (1, 2, 3,
     5, 6, 0,
     7, 8, 4),

    (1, 2, 3,
     5, 8, 6,
     0, 7, 4)
)

# Run A* Search
p.AStar()
