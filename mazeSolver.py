import csv,os,time,sys,random

class SolveMaze:

    def __init__(self, choice):
        self.maze = self.get_maze(f"mazes\\maze{choice}.csv")
        self.height = len(self.maze)
        self.width = len(self.maze[0])
        self.solutions = 0

    @staticmethod
    def get_maze(file):
        f = open(file,'r')
        reader = csv.reader(f)
        maze = []
        for line in reader:
            maze.append(line)
        return maze

    @staticmethod
    def display_maze(m, path):
        m2 = []
        for row in m:
            m2.append(row[:])
        m2[path[0][0]][path[0][1]] = "A"
        for item in path[1:]:
            m2[item[0]][item[1]] = "."
        m2[path[-1][0]][path[-1][1]] = "M"
        
        if path[0] == (0, 0):
            m2[0][0] = "1"
        
        draw = ""
        
        for row in m2:
            for item in row:
                item = str(item).replace("1","█")
                item = str(item).replace("2"," ")
                item = str(item).replace("0"," ")
                draw += item
            draw += "\n"
        print(draw)
        
    def move(self, path):
        # solution with backtracking

        time.sleep(0.3)
        cur = path[-1]
        self.display_maze(self.maze, path)

        possibilities = [(cur[0],cur[1] + 1),(cur[0],cur[1]- 1),(cur[0] + 1, cur[1]),(cur[0]-1, cur[1])]
        # create a different path each time
        random.shuffle(possibilities)
        
        for item in possibilities:
            if item[0] < 0 or item[1] < 0 or item[0] >= self.height or item[1] >= self.width:
                continue
            elif self.maze[item[0]][item[1]] in ["1","2"] :
                continue
            elif item in path:
                continue
            elif self.maze[item[0]][item[1]] == "B":
                path = path + (item,)
                self.display_maze(self.maze,path)
                input("Solution found! Press enter to finish")
                sys.exit()
            else:
                newpath = path + (item,)
                self.move(newpath)
                self.maze[item[0]][item[1]] = "2"
                self.display_maze(self.maze,path)

    def solve(self, path):
        # solution without backtracking

        time.sleep(0.1)
        cur = path[-1]
        self.display_maze(self.maze, path)
        
        possibilities = [(cur[0],cur[1] + 1),(cur[0],cur[1]- 1),(cur[0] + 1, cur[1]),(cur[0]-1, cur[1])]
        # create a different path each time
        random.shuffle(possibilities)

        for item in possibilities:
            if item[0] < 0 or item[1] < 0 or item[0] >= len(self.maze) or item[1] >= len(self.maze[0]):
                continue
            elif self.maze[item[0]][item[1]] == "1":
                continue
            elif item in path:
                continue
            elif self.maze[item[0]][item[1]] == "B":
                self.solutions += 1
                path = path + (item,)
                self.display_maze(self.maze,path)
                self.maze[item[0]][item[1]] = "B"
                print("Solution found! Current solutions = " + str(self.solutions))
                time.sleep(0.3)
                return
            else:
                newpath = path + (item,)
                self.solve(newpath)
                self.display_maze(self.maze,path)

def main():
    mazesList = []
    for i in range(len(os.listdir("mazes"))):
        mazesList.append(i + 1)     
    print("Choose maze:\n")
    for m in mazesList:
        print(f"Maze {m}:")
        mazeChoice = SolveMaze.get_maze(f"mazes\\maze{m}.csv")
        SolveMaze.display_maze(mazeChoice, ((0, 0), ))
    
    while True:
        # choose maze
        choice = int(input(f"Enter maze selection [1-{len(mazesList)}]: "))
        if 1 <= choice <= len(mazesList):
            solve = input("Do you want to fully solve? [y/n]: ")
            # choose to fully solve or find a solution
            if solve == "y":
                maze = SolveMaze(choice)
                maze.solve(((1, 0), ))
                print("Total possible solutions = " + str(maze.solutions))
                sys.exit()
            elif solve == "n":
                maze = SolveMaze(choice)
                maze.move(((1, 0), ))
            else:
                print("Invalid Input. Enter either y or n")
        else:
            print("Invalid Input. Enter an integer between 1 and " + str(len(mazesList)))

main()