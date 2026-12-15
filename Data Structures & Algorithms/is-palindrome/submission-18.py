class Solution:
    def isPalindrome(self, s: str) -> bool:
        rev_str = ""

        for i, char in enumerate(s):
            if char.isalnum():
                rev_str+=char.lower() #normalize and reverse string
        
        if rev_str == rev_str[::-1]:
            return True
        return False
            