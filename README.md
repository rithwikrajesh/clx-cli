# clx-cli
## What is this?
clx-cli is a calculator that runs in your command terminal. The user inputs an expression like 3+(4*3)/9 and the calculator will output the result. 

## Instructions to use
The calculator understands these operators: %,^,*,(,),-,+,/,x
Go ahead and type in that big math expression you've been holding on to!

## About the code
The program first directs the given expression into a formatter function which removes all whitespaces and adds an ending and starting parentheses. It then pushes the expression into the bodmas function which uses postfix logic to place brackets inside the expression in a way that simply following the precedency of the brackets, achieves bodmas order. The master function finds the innermost parentheses () pair and replaces that with the corresponding result. It uses recursion to succesfully solve all parentheses pairs until there are none left. 

Initially, I had this bi"g parser function that evaualted expressions from left to right. My next steps were to make a new function which physically (or digitally!) rerranges the operand and operators so as to make it follow bodmas (pemdas). That would've been kind of difficult to implement and fortunately, I learnt about postfix notation. Using the logic from postfix, I added a function that packs two operands and an operator into a bracket () following the precedency of operators. The master function (which I had already coded) was the final piece of the puzzle as it is literally about solving the innermost bracket () and moving outwards. 

One of the biggest issues I faced in this project was on how to distinguish between the subtraction sign (eg. 10-4) and the unary negative sign (eg. -9). With the power of my new tokenizer that problem was fixed as it dynamically accounted for the - sign by checking what was before and after it.

## Tech Used
Language: Python 3.11.15
Dependencies: None

## Installation Guide

## AI Usage
I used AI to create good edge-case test expressions, to verify its answers, to learn how postfix works and to learn how to internally parse and incorporate scientific notation into the expresssion logic. 


## Clips
![alt text](image.png)
![alt text](image-1.png)
![alt text](image-2.png)


