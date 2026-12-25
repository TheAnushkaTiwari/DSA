def shift(c,x):
    temp=ord(c)+int(x)
    return chr(temp)
class Solution:
    def replaceDigits(self, s: str) -> str:
        n=len(s)
        new_s=''
        for i in range(0,n):
            if ord(s[i])>=97 and ord(s[i])<=122:
                 new_s+=s[i] 
            else:
                new_char=shift(s[i-1],s[i])
                new_s+=new_char
        return new_s