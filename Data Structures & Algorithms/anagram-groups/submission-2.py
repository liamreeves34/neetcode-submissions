class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #early exits?
        
        
        #for every word in the list, sort all of the characters and make that a key in a map
        anagrams = {}
        for word in strs:
        #iterations check if the sorted letters are in the map and
            sorted_word = str(sorted(word))

            if sorted_word in anagrams:
            #if so, we append a value to the key's list.
                anagrams[sorted_word].append(word)
            else:
            #if not, make a new list
                anagrams[sorted_word] = [word]


        #after filling the list, we build the return list which is also O(n)
        return list(anagrams.values())