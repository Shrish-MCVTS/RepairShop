import os
#clearing console

def get_reciept():
    ctype = input("Computer Model: ")
    repair = input("Repairs Needed: ")
    cost = float(input("Cost of Repairs: "))
    who = input("Employee: ")
    return ctype,repair,cost,who
#getting input

def print_reciept(ctype,repair,cost,who):
    print(f'Computer Model: {ctype}')
    print(f'Repairs Needed: {repair}')
    print(f'Cost: ${cost}')
    print(f'Employee: {who}')
#print reciept
def main():
    os.system('cls||clear')
    ctype,repair,cost,who = get_reciept()
    os.system('cls||clear')
    print_reciept(ctype,repair,cost,who)
main()