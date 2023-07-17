class Solution:
    def findWords(self, words: List[str]) -> List[str]:
        keyboard = {
            1: set("qwertyuiop"),
            2: set("asdfghjkl"),
            3: set("zxcvbnm")
        }
        arr = []
        for i in range(len(words)):
            end = False
            j = 0
            row = set()
            while end == False and j<len(words[i]):
                for key,value in keyboard.items():
                    if(words[i][j].lower() in value):
                        row.add(key)
                        break
                if(len(row)>1):
                    end = True
                j = j + 1
            if end == False:
                arr.append(words[i])
        return arr