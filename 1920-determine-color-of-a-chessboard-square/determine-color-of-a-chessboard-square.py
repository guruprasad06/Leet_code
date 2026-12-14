class Solution:
    def squareIsWhite(self, coordinates: str) -> bool:
        row=ord(coordinates[0])+ord("1")-1
        col=int(coordinates[1])
        return True if(row+col)%2==1 else False