class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        n=len(words)
        check=''
        i=0
        while i!=n:
            check+=words[i]
            if s==check:
                return True
            i+=1
        return False

        