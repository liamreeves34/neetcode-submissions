from collections import deque
class Solution:
    def isPalindrome(self, s: str) -> bool:
        #edge cases
        #1. palindromes ignore case
        #2. palindromes igronre non-alphanumeric characters

        #the language of palindromes can be solved using push down automatas, which in this case we can push every node of a string into a stack
        stack = deque()
        normalized = []
        for i in s:
            if i.isalnum():
                stack.appendleft(i.lower())  #build the correct, backwards string
                normalized.append(i.lower()) #build the correct, normalized string
        
        for i, char in enumerate(stack):
            if normalized[i] == char:
                continue
            else:
                return False


        return True