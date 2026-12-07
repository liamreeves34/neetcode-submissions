class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #loop through first string and count how many of each letters there are in s
        dic = {}
        for i in s:
            if dic.get(i):
                dic[i] +=1
            else:
                dic[i] = 1
        dic2 = {}
        for i in t:
            if dic2.get(i):
                dic2[i] +=1
            else:
                dic2[i] = 1
        if dic == dic2:
            return True
        else:
            return False

         