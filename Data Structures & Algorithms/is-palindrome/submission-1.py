class Solution:
    def isPalindrome(self, s: str) -> bool:
        def toLowercase_ASCII(c:str)-> int:
            code = ord(c)
            if 65 <= code <= 90 :
                code = ord(c) + 32
            return code
        
        def isalnum(c:str)-> bool:
            code = ord(c)
            return(
                (65 <= code <= 90)
                or (97 <= code <= 122)
                or (48 <= code <= 57)
            )

        left = 0
        right = len(s) - 1
        while left < right:
            while left < right and not isalnum(s[left]):
                left += 1
            while left < right and not isalnum(s[right]):
                right -= 1
            if toLowercase_ASCII(s[left]) != toLowercase_ASCII(s[right]):
                return False
            left += 1
            right -= 1
        return True