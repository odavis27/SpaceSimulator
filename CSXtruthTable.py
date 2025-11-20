def flip(b):
    if b:
        return False
    else:
        return True
def equation(a,b,c,d,e,f):
    na=flip(a)
    nb=flip(b)
    nc=flip(c)
    nd=flip(d)
    ne=flip(e)
    nf=flip(f)
    print(nf,f)
    output = 0
    if (a and b and nd):
        output=1
    if (a and nb and c):output=1
    if (a and e and nb):output=1
    if (a and e and nc):output=1
    if (a and e and nd):output=1
    if (f and nb):output=1
    if (f and nc):output=1
    if (f and nd):output=1
    if (f and ne):output=1
    if (f and na):output=1
    return output

with open('truthTable.csv', 'w') as f:
    for i in range(2**6):
        
        nmb=bin(i+1)[2:]
        leading_zeros = ''
        for i in range(6-(len(nmb))):
            leading_zeros = leading_zeros+'0'
        nmb=leading_zeros+nmb

        #print(nmb)
        #print(i)
        output=equation(int(nmb[0]),int(nmb[1]),int(nmb[2]),int(nmb[3]),int(nmb[4]),int(nmb[5]))
        f.write(''.join([i+',' for i in nmb]))
        f.write(','+str(output)+'\n')