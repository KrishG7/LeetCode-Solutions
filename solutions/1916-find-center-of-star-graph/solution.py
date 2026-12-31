class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        # deg={}
        # for u,v in edges:
        #     deg[u]=deg.get(u,0)+1
        #     deg[v]=deg.get(v,0)+1
        # for nodes,count in deg.items():
        #     if count==len(edges):
        #         return nodes
        if edges[0][0] in edges[1]:
            return edges[0][0]
        return edges[0][1]

