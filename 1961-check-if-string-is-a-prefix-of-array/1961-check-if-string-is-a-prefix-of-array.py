class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        str1 = ""
        for i in range(len(words)):
            str1 += words[i]

            if str1 == s:
                return True
            
            if len(str1) > len(s):
                return False
        
        return False