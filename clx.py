import postfix

#stopping elements
stp = ['%','^','*','**',"(",')','-','+','/','x']
no = ['1','2','3','4','5','6','7','8','9','0','.']


def parser(exp):
    for i in exp: 
        if i in stp:
            st = 1
            break
        else: 
            st = 0
    if st == 0:
        return exp
    else: 
        #Going to make new logic for parser
        #let exp = 55x333/55
        new_exp = exp
    

        no_op = 0
        for i in exp:
            if i in stp:
                no_op+=1

        #for i in range (no_op):
        cur = checker(new_exp)
        res = evaluater(cur)
        #print('res',str(res))

        c=0
        for i in new_exp:
            if i in stp:
                c+=1

        new_cur = ''
        for i in cur:
            new_cur += i
            cur = new_cur

        if c !=0:
            new_exp=new_exp.replace(cur,str(res))
        #print(new_exp)
        

        return parser(new_exp)



def master(exp):
    if not( stp_check(exp) ):
        return exp
    
    elif not( para_check(exp) ):#if it doesn't have any paras, then return the solution
        return parser(exp)
        print("yello")
    
    else:
        #if it does have paras, isolate the exp inside the para...
        #5*(3+(14/7)) -> 5*(3 + 2) -> 5*5

        fp = bp =fpt= 0
        new_exp = ''
        for i in exp:
            if i == '(':
                #start para sequence
                fp +=1
                fpt+=1
            elif i == ')':
                fp -=1
                bp+=1
            if fpt == bp and fpt>0:
                break
            elif fp > 0 :#and not(fp==1 and bp ==0) :
                new_exp+=i
                #print(new_exp)
        new_exp = new_exp[1:]
        '''new_exp = new
        #isolates inner para in new_exp
        #print("new_exp:",new_exp)'''
        res = master(new_exp)
        exp = exp.replace('('+new_exp+(')'),res)
        return master(exp)

def stp_check(exp):
    st = False
    for i in exp:
        if i in stp:
            st = True
            break
    return st


def para_check(exp):
    st = False
    for i in exp:
        if i =='(':
            st = True
    return st


def error(exp):
    pass
    print(exp)
    print("There's something wrong with your expression!")

def checker(exp):
    #checks if the given expresssion is computable 
    
    ss = bs = 0
    a = b = o = ''
    for i in exp:
        #until i changes list identity add i to a
        if i in no and ss == 0:
            a+=i
        elif i in stp and bs ==0:
            o+=i
            ss = 1
        elif i in no:
            b+=i
            bs+= 1
        else:
            break
        
    '''print('a',a)
    print('o',o)
    print('b',b)'''
    return [a,o,b]
        




def evaluater(exp):
    x = float(exp[0])
    y = float(exp[-1])
    op = exp[1]

    if op == '*' or op == 'x':
        return x*y
    elif op == '+':
        return x+y
    elif op == '-':
        return x-y
    elif op == '**' or op =="^":
        return x**y
    elif op == '%':
        return x%y
    else:
        return x/y

def formater(exp):
    new_exp = strr = ''
    for i in exp:
        if i != ' ':
            new_exp+=i
    if new_exp[0] !='(' and new_exp[-1] !=')':
        new_exp+=')'
        strr = '('+new_exp
    
        new_exp = strr
    return new_exp
    


def main():
    print("==================================================================")
    print("Welcome to clx-cli, your personal command line based calculator.")
    print("Type in your expression and I'll solve it up for ya!")
    print("==================================================================")

    exp = input(">>>")
    expp = formater(exp)
    print(expp)
    exppp = postfix.bodmas(expp)
    print(">>>Solution:",master(exppp))
    

if __name__ == "__main__":
    main()