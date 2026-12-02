#second max
l=[10,32,45,2,43,4]
firstmax=0
secondmax=0
for i in l:
    if i>firstmax:
        secondmax=firstmax
        firstmax=i
    elif i>secondmax and i<firstmax:
        secondmax=i
print("second maximum number in the array",secondmax)