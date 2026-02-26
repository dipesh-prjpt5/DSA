arr = [-30,-40,-60, -10,-20]

# get second highest element of array

def getSecondhighest(arr):
    
    if len(arr) < 2:
        return None
    
    highest = float('-inf')
    secondhighest = float('-inf')
    
    for num in arr:
        if(highest<num):
            secondhighest=highest
            highest=num
        elif(secondhighest<num and highest!=num):
            secondhighest=num
            
    return secondhighest
    
print(getSecondhighest(arr))