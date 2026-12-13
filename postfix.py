stp = ['%','^','*','**',"(",')','-','+','/','x']
no = ['1','2','3','4','5','6','7','8','9','0','.']

def bodmas(exp):

    chunk = []
    waiting = []
    count = 0
    for i in exp:
        #print('c',chunk)
        #print('w',waiting)
        if i in'(':
            waiting.append(i)
       
        elif i in no or i == '.': # if i is a number add it to chunk
            if chunk != [] and (exp[count-1] in no or chunk[-1] == '-'):
                chunk[-1]+=i
    
            else:
                chunk.append(i)

        elif i == '-':
            if count == 0 or exp[count - 1] in '(*x/%-+':
                chunk.append(i)
            else: 
                if i ==')':
                    for i in waiting[::-1]:
                        if i == '(':
                            del waiting[-1]
                            break
                        else:
                            chunk = pack(chunk,waiting)
                            del waiting[-1]
                
                
                elif waiting == [] or waiting[-1] =='(' or rank(waiting[-1]) > rank(i):              # if waiting is empty, add 
                    waiting.append(i)                                                                # if the operator in empty is of lesser rank, add 
                else:      
                    while waiting != [] and waiting[-1] != '(' and rank(waiting[-1])  <= rank(i):    # if is of higher rank or equal, do this
                        chunk = pack(chunk,waiting)                                                  # do this
                        del waiting[-1]                                                              # update waiting
                    waiting.append(i)                                                                # add i to waiting

        else:# if i is a operator then check
            if i ==')':
                for i in waiting[::-1]:
                    if i == '(':
                        del waiting[-1]
                        break
                    else:
                        chunk = pack(chunk,waiting)
                        del waiting[-1]


            elif waiting == [] or waiting[-1] =='(' or rank(waiting[-1]) > rank(i):              # if waiting is empty, add 
                waiting.append(i)                                                                # if the operator in empty is of lesser rank, add 
            else:      
                while waiting != [] and waiting[-1] != '(' and rank(waiting[-1])  <= rank(i):    # if is of higher rank or equal, do this
                    chunk = pack(chunk,waiting)                                                  # do this
                    del waiting[-1]                                                              # update waiting
                waiting.append(i)                                                                # add i to waiting
        count+=1
    #print('c',chunk)
    #print('w',waiting)
    for i in range(len(waiting)):
        chunk = pack(chunk,waiting)
        del waiting[-1]
    return chunk[0]

def pack(chunk,waiting):# packs the last 2 numbers with the last operator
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

