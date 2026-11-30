

#import random

#print('\u25CF\u250C\u2500\u2510\u2502\u2514\u2518')

# ●┌─┐│└┘


#"┌──────────┐"
#"│          │"
#"│          │"
#"│          │"
#"│          │"
#"└──────────┘"

#dice



# functions

#def happy_birthday(n, p):
 #   print(f'happy birthday to {n}!')
  #  print(f'how old are you now {p}')
   # print('happy birthday to you!')
    #print()

#happy_birthday('yonnie', 20)
#happy_birthday('bonnie', 25)
#happy_birthday('tonnie', 30)

#def display_invoice(name, amount, due_date):
#    print(f'hey {name} ')
 #   print(f'your bill summing to ${amount} would be due on {due_date}')

#display_invoice('yonnie', 250.03, '2/2/2021')

def add(j, o):
    z=j+o
    return z

def subtract(j, o):
    z=j-o
    return z

def multiply(j, o):
    z=j*o
    return z

def divide(j, o):
    z=j/o
    return z

print(add(5,4))
print(subtract(6,9))
print(multiply(9, 5))
print(divide(10,6))


def create_name(first, last):
    first= first.capitalize()
    last= last.capitalize()
    return first+" "+last

full_name = create_name('otedola', 'joe')
print(full_name)

def net_price(list_price, discount=0.6, tax=0.5):
    return list_price*(1-discount)*(1+tax)

print(net_price(200))

import time

def count(end, start=0):
    for x in range(start, end):
        print(x)
        time.sleep(1)
    print('done!!!')

count(20, 15)