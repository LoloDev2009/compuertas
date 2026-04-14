#This program is a complex calculator that uses logical operators such as AND, OR, and NOT to perform various calculations based on user input. The program will prompt the user to enter the operation they want to perform, and then it will ask for the necessary inputs to complete the calculation. 
import time
import re

def calculator():
    results = []
    print("Welcome to the Complex Calculator!")
    print("The operations you can perform are:")
    print("1. AND")
    print("2. OR")
    print("3. NOT")
    print("4. XOR")
    print("5. NAND")
    print("6. NOR")
    print("7. XNOR")
    print("This calculator supports operations on multiple binary inputs. Up to 5 inputs can be used, labeled as A, B, C, D, and E.")
    inputs = input("Enter the length of the inputs you want to perform the operation with: ")
    operation = input("Enter the operation you want to perform: ")

    global start
    start = time.perf_counter()
    #UNMBER OF INPUTS: example if the user enters 4 the imputs ill go from 0000 to 1111
    inputs_list = []
    for i in range(2 ** int(inputs)):
        binary_input = format(i, '0' + str(inputs) + 'b')
        inputs_list.append(binary_input)

    mod_operation = operation.upper()
    print("Debbuging: ", mod_operation)

    # complex ones first
    mod_operation = mod_operation.replace("XNOR", "==")
    mod_operation = mod_operation.replace("XOR", "^")

    # NAND / NOR with regex
    mod_operation = re.sub(r'(\w+)\s*NAND\s*(\w+)', r'not (\1 and \2)',     mod_operation)
    mod_operation = re.sub(r'(\w+)\s*NOR\s*(\w+)', r'not (\1 or \2)', mod_operation)

    # simple ones
    mod_operation = mod_operation.replace("AND", "and")
    mod_operation = mod_operation.replace("OR", "or")
    mod_operation = mod_operation.replace("NOT", "not")

    # fix NOT precedence
    mod_operation = re.sub(
        r'not\s+(\w+)',
        r'(not \1)',
        mod_operation
    )

    operation = mod_operation
    print("Debbuging: ", operation)

    for input_value in inputs_list:
        working_operation = operation
        print(f"Input: {input_value}")

        input_value = input_value[::-1]

        try: working_operation = working_operation .replace("A", input_value[0])
        except IndexError:
            pass
        try: working_operation = working_operation.replace("B", input_value[1])
        except IndexError:
            pass
        try: working_operation = working_operation.replace("C", input_value[2])
        except IndexError:
            pass
        try: working_operation = working_operation.replace("D", input_value[3])
        except IndexError:
            pass
        try: working_operation = working_operation.replace("E", input_value[4])
        except IndexError:
            pass

        print("Debbuging: ", working_operation)
        results.append(eval(working_operation))


    for i in range(len(inputs_list)):
        print(f"{inputs_list[i]}: {results[i]}")


calculator()

end = time.perf_counter()
print(f"Execution time: {round(end - start, 2) if end - start >= 0.000 else (end-start)}s")