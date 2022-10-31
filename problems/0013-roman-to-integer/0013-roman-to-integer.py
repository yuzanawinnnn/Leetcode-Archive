class Solution:
    def romanToInt(self, s: str) -> int:
        roman = ["I","V","X","L","C","D","M"]
        numb  = [1,5,10,50,100,500,1000]
        addition = 0
        ss = list(s)
        for i in range(len(ss)):
            for j in range(len(roman)):
                if(ss[i] != "#" and i==len(s)-1 and s[i] == roman[j]):
                    addition += numb[j]
                    ss[i] =="#"
                elif(ss[i] !="#" and s[i] == roman[j] and i<len(s)-1):
                    if(ss[i:i+2] == ['I','V']):
                        addition += 4
                        ss[i] = ss[i+1] = "#"
                    elif(ss[i:i+2] == ['I','X']):
                        addition += 9
                        ss[i] = ss[i+1] = "#"
                    elif(ss[i:i+2] == ['X','L']):
                        addition += 40
                        ss[i] = ss[i+1] = "#"
                    elif(ss[i:i+2] == ['X','C']):
                        addition += 90
                        ss[i] = ss[i+1] = "#"
                    elif(ss[i:i+2] == ['C','D']):
                        addition += 400
                        ss[i] = ss[i+1] = "#"
                    elif(ss[i:i+2] == ['C','M']):
                        addition += 900
                        ss[i] = ss[i+1] = "#"
                    else:
                        addition += numb[j]
        return (addition)