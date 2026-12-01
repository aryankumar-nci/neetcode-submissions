class Solution:
    def isPalindrome(self, x: int) -> bool:
        copy = x
        reverse = 0
        while(x>0):
            digit = x%10
            reverse = (reverse*10)+digit
            x=x//10
        return copy==reverse