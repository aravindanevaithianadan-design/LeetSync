from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        
        # 1. Union-Find helper functions
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])  # Path compression
            return parent[x]
            
        def union(x, y):
            rootX, rootY = find(x), find(y)
            if rootX != rootY:
                parent[rootX] = rootY
                
        # 2. Connect all swappable pairs
        for a, b in pairs:
            union(a, b)
            
        # 3. Group indices by their connected component root
        groups = defaultdict(list)
        for i in range(n):
            groups[find(i)].append(i)
            
        # 4. Sort characters within each component and rebuild string
        res = list(s)
        for indices in groups.values():
            # indices are already in ascending order because we looped i from 0 to n-1
            chars = [s[i] for i in indices]
            chars.sort()
            
            for idx, char in zip(indices, chars):
                res[idx] = char
                
        return "".join(res)
