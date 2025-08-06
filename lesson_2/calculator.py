def prompt(message):
    print(f"==> {message}")

def invalid_number(number_str):
    try:
        if int(number_str):
            pass
    except ValueError:
        return True

    return False

def invalid_operation(string):
    return string not in ['1', '2', '3', '4']

prompt('Welcome to the Calculator!')

prompt("What's the first number?")
number1 = input()

while invalid_number(number1):
    prompt("Hmm that is not a number. Try again:")
    number1 = input()

prompt("What's the second number?")
number2 = input()

while invalid_number(number2):
    prompt("Hmm that is not a number. Try again:")
    number2 = input()

prompt('''What operation would you like to perform?
1) Add 2) Subtract 3) Multiply 4) Divide''')
operation = input()

while invalid_operation(operation):
    prompt("Please choose 1, 2, 3 or 4:")
    operation = input()

match operation:
    case '1':
        result = int(number1) + int(number2)
    case '2':
        result = int(number1) - int(number2)
    case '3':
        result = int(number1) * int(number2)
    case '4':
        result = int(number1) / int(number2)

prompt(f"The result is {result}")
