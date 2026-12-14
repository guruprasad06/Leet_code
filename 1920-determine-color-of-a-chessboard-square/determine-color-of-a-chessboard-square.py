class Solution:
    def squareIsWhite(self, coordinates: str) -> bool:
        row=ord(coordinates[0])-ord("a")+1
        col=int(coordinates[1])
        return False if (row+col)%2==0 else True
        print(row,col)