class Solution:
    def isValid(self, s: str) -> bool:
        #()[] is valid
        #[()] is also valid
        #we need to handle pair adjacency as well as nested cases

        stack = [] #indexing from -1 is the best way to imitate a stack as we append to the end and pop from end.
        closing = { '}': '{', ']': '[', ')': '('} #
        
        for char in s:
            if char in closing:
                if stack and stack[-1] == closing[char]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(char)

        return True if not stack else False
        #algo structure:
        # push every char onto stack
        # for every push we check if the last push matches an opening parenthasis we have seen. if so, we pop both from stack.
        #