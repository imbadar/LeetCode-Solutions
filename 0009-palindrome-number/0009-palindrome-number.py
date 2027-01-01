class Solution:
    def isPalindrome(self, x: int) -> bool:
        strings = str(x)
        return strings == strings[::-1]