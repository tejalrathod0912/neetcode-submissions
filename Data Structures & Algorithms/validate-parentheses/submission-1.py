class Solution:
    def isValid(self, s: str) -> bool:

        map_dic:dict[int,int] = {"}":"{","]":"[",")":"("}
        store: list[str] = []

        if not s:
            return False
        
        for st in s:
            if st not in map_dic:
                store.append(st)
            else:
                if not store:
                    return False
                
                ans = store.pop()

                if map_dic[st] != ans:
                    return False 
                continue
        if not store:
            return True
        else:
            return False 