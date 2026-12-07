class Solution:
    def partition(self, s: str) -> list[list[str]]:
        res = []
        def bt(i,path):
            if i == len(s):
                res.append(path[:])
                return
            for j in range(i+1,len(s)+1):
                x = s[i:j]
                if x == x[::-1]:
                    path.append(x)
                    bt(j,path)
                    path.pop()

        bt(0,[])
        return res