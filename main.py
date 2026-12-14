class Grid:
    def __init__(self, Layout):
        self.Layout=Layout
        self.Rows=len(Layout)
        self.Cols=len(Layout[0])
        for row in range (self.Rows):
            for col in range (self.Cols):
                if Layout[row][col] == 'S':
                    self.Start=(row,col)
                if Layout[row][col] == 'G':
                    self.Goal=(row,col)
    def InBounds(self,Row,Col):
        if (0 <= Row < self.Rows) and (0 <= Col < self.Cols):
            return  True
        else:
            return False
    def CanWalk(self, Row, Col):
        if self.Layout[Row][Col] != '#':
            return True
        else:
            return False
    def Surrounding(self,Row,Col):
        PossibleMovements=[]
        if  self.InBounds(Row+1,Col) and self.CanWalk(Row+1,Col):
            PossibleMovements.append((Row+1,Col))
        if  self.InBounds(Row-1,Col) and self.CanWalk(Row-1,Col):
            PossibleMovements.append((Row-1,Col))
        if  self.InBounds(Row,Col+1) and self.CanWalk(Row,Col+1):
            PossibleMovements.append((Row,Col+1))
        if  self.InBounds(Row,Col-1) and self.CanWalk(Row,Col-1):
            PossibleMovements.append((Row,Col-1))
        return PossibleMovements
    def Display(self,Path=None):
        if Path == None:
            for row in range (self.Rows):
                for col in range (self.Cols):
                    print(self.Layout[row][col],end=' ')
                print()
        else:
            for row in range (self.Rows):
                for col in range (self.Cols):
                    if (row,col) in Path and (self.Layout[row][col]!= 'S' and self.Layout[row][col]!= 'G'):
                        print('&',end=' ')
                    else:
                        print(self.Layout[row][col], end=' ')
                print()

map_1 = [
    ['S', '.', '.', '#', '.'],
    ['.', '#', '.', '#', '.'],
    ['.', '#', '.', '.', '.'],
    ['.', '.', '#', '#', '.'],
    ['#', '.', '.', '.', 'G']
]
class PathFinder:
    def __init__(self,Map):
        self.Map=Map
    def BFS(self):
        Visited= {self.Map.Start}
        Came_From={}
        Next_Explore=[self.Map.Start]
        Found=False
        while len(Next_Explore) > 0 and not Found:
            Current = Next_Explore.pop(0)
            for position in self.Map.Surrounding(Current[0],Current[1]):
                if Current == self.Map.Goal:
                    Found = True
                else:
                    if position not in Visited:
                        Next_Explore.append(position)
                        Came_From[position] = Current
                        Visited.add(position)
        return Found, Came_From
    def FindPath(self):
        Current = self.Map.Goal
        Path=[self.Map.Goal]
        Found, Came_From = self.BFS()
        if Found:
            while Came_From[Current] != self.Map.Start:
                Path.append(Came_From[Current])
                Current = Came_From[Current]
            Path.append(self.Map.Start)
            Path.reverse()
            return Path
        else:
            return None
map_1=Grid(map_1)
Path=PathFinder(map_1).FindPath()
map_1.Display(Path)