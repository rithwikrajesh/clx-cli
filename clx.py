import postfix

#stopping elements
stp = ['%','^','*',"(",')','-','+','/','x']
no = ['1','2','3','4','5','6','7','8','9','0','.']
4.0
def master(exp):
    if not( stp_check(exp) ):
        return exp
    
    elif not( para_check(exp) ):#if it doesn't have any paras, then return the solution
        return str(evaluater(tokenizer(exp)))
    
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
    count = 0
    for i in range(1,len(exp)):
        if exp[i] in stp and exp[i-1] not in 'Ee':
            st = True
            break
    '''for i in exp[1:]:
        if i in stp:
            st = True
            break'''
    return st


def para_check(exp):
    st = False
    for i in exp:
        if i =='(':
            st = True
    return st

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

    return [a,o,b]

def tokenizer(exp):
    count = 0
    operator_index = 0
    for i in exp:
        if count >0 and i in stp:
            if i in '-+' and exp[count-1] in 'eE':
                pass
            else:
                operator_index = count
                break

        count+=1
    
    a = exp[:operator_index]
    o = exp[operator_index:operator_index+1]
    b = exp[operator_index+1:]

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

def error(exp):
    # check for bp and fp equal number
    if exp.count('(') != exp.count(')'):
        return "Mismatched Parentheses"
     #check if all i is in no stp
    for i in exp:
        if i not in no and i not in stp:
            return "Unknown Symbols"
        


def main():
    print("==================================================================")
    print("Welcome to clx-cli, your personal command line based calculator.")
    print("Type in your expression and I'll solve it up for ya!")
    print("==================================================================")

    exp = input(">>>")
    any_err = None
    any_err = error(formater(exp))

    if any_err != None:
        print(exp)
        print(any_err)
    else:
        try:
            prob = postfix.bodmas(formater(exp))
            print(">>>Solution:",master(prob))
        except ZeroDivisionError:
            print(exp)
            print("Cannot divide by zero!")
        except Exception as e:
            print('Error Reason:',e)


    
    

if __name__ == "__main__":
    main()