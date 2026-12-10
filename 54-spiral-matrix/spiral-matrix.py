class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        res=[]
        while matrix:
            res+=matrix.pop(0) if matrix else []
            if matrix:
                for i in matrix:
                    if i:
                        res+=[i.pop()]
            res+=matrix.pop()[::-1] if matrix else []
            if matrix:
                for i in matrix[::-1]:
                    if i:
                        res+=[i.pop(0)]
        return res