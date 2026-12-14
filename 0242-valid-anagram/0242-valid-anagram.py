class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # if sorted(s) == sorted(t):
        #   return True
        # return False         

        if len(s) != len(t):
          return False
        counts = [0] * 26
        for i in range(len(s)):
          s_index = ord(s[i]) - ord('a')
          t_index = ord(t[i]) - ord('a')
          counts[s_index] +=1
          counts[t_index] -=1
        for count in counts:
          if count !=0:
            return False
        return True    