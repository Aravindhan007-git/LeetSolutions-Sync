class Solution:
    def detectCapitalUse(self, word: str) -> bool:
        word = list(word)
        n = len(word)
        f = True
        cl = 0
        for i in range(n):
            if i == 0 and (ord(word[i]) >= 65 and ord(word[i]) <= 90):
                cl += 1
                f = True
            elif i > 0 and (ord(word[i]) >= 65 and ord(word[i]) <= 90):
                cl += 1
                f = False
        if cl == n:
            return True
        else:
            return f