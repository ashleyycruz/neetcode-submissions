class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        # create a hashmap

        my_dict = {}

        # go through the keys 
        # if they have the same value as the anagram 
        # if not they create a new key to value pair

        for word in strs:  # takes one word at a time 
            key = "".join(sorted(word)) # sorts the letters and gives you a list 

            if key in my_dict:
                my_dict[key].append(word)
            else: 
                my_dict[key] = [word]     

        # return the list made 

        return list(my_dict.values())

      
