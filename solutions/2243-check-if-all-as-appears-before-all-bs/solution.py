class Solution:
    def checkString(self, s: str) -> bool:
        foundB=False
        for w in s:
            if w=='b':
                foundB=True
            elif foundB:
                return False
        return True

