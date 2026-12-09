class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n=len(s)
        head=0
        while head<n:
            if s[head]==s[n-head-1]:
                return head
            else:
                head+=1
        return -1