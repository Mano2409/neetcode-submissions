class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:

        u=edges[0][0]
        v=edges[0][1]
        if  u in edges[1]:
            return u 
        return v        