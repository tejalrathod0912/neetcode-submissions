class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        if not strs:
            return encoded_string
        

        for s in strs:
            encoded_string += str(len(s))+"#"+s
        return encoded_string
        
# 5#Hello5#World
    def decode(self, s: str) -> List[str]:

        result = []
        if not s:
            return result
        
        i = 0

        while (i < len(s)):
            j = i

            while (s[j] != "#"):
                j= j+1
            
            starts_s = j+1
            length = int(s[i:j])
            ends_s = length + starts_s
           
            answer = s[starts_s:ends_s]
        
            result.append(answer)

            i = ends_s
        return result
            

