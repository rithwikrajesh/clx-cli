stp = ['%','^','*','**',"(",')','-','+','/','x']
no = ['1','2','3','4','5','6','7','8','9','0','.']

def bodmas(exp):

    chunk = [] #list to store the numbers in
    waiting = [] #list to store the operators in
    count = 0
    for i in exp:
        if i == '(':
            waiting.append(i)

       # if i is a number add it to chunk
        elif i in no or i == '.': 

            #accounts for double digit numbers and decimal numbers
            if chunk != [] and (exp[count-1] in no or chunk[-1] == '-'):
                chunk[-1]+=i
            else:
                chunk.append(i)

        # - is considered as a special case as it could indicate subtraction or the unary negative
        elif i == '-':
            if count == 0 or exp[count - 1] in '(*x/^%-+':
                if exp[count+1] == '(':
                    #checks if its -(3+4) to give 0-(3+4)
                    chunk.append('0')
                    waiting.append(('-'))
                else:
                    chunk.append(i)

            #if the - is subtraction,
            else: 
                if waiting == [] or waiting[-1] =='(' or rank(waiting[-1]) > rank(i):                             # if waiting is empty, add 
                    waiting.append(i)                                                                             # if the operator in empty is of lesser rank, add 
                else:      
                    while waiting != [] and waiting[-1] != '(' and rank(waiting[-1])  <= rank(i) and i != "^":    # if is of higher rank or equal, do this
                        chunk = pack(chunk,waiting)                                                               # do this
                        del waiting[-1]                                                                           # update waiting
                    waiting.append(i)                                                                             # add i to waiting

        # same code as above, for all other operators
        else:
            if i ==')':
                for i in waiting[::-1]:
                    if i == '(':
                        del waiting[-1]
                        break
                    else:
                        chunk = pack(chunk,waiting)
                        del waiting[-1]


            elif waiting == [] or waiting[-1] =='(' or rank(waiting[-1]) > rank(i):                          # if waiting is empty, add 
                waiting.append(i)                                                                            # if the operator in empty is of lesser rank, add 
            else:      
                while waiting != [] and waiting[-1] != '(' and rank(waiting[-1])  <= rank(i) and i!= '^':    # if is of higher rank or equal, do this
                    chunk = pack(chunk,waiting)                                                              # do this
                    del waiting[-1]                                                                          # update waiting
                waiting.append(i)                                                                            # add i to waiting
        count+=1    

    #packs what ever is left in the waiting list
    for i in range(len(waiting)):
        chunk = pack(chunk,waiting)
        del waiting[-1]
    return chunk[0]

# packs the last 2 numbers with the last operator
def pack(chunk,waiting):
    new_str = '('+chunk[-2] + waiting[-1] + chunk[-1]+')'
    chunk = chunk[0:-2]
    chunk.append (new_str)# updates chunk
    return chunk

def rank(op):
    if op in '^':
        return 1
    elif op in '+-':
        return 3
    elif op in 'x*/%':
        return 2

