# დავალება9.1

int_list = [10, 20, 30, 40]

def add_number(number):
    global int_list
    int_list.append(number)


add_number(50)

print(int_list)


# დავალება9.2

def sum_numbers(numbers):
    total = 0

    for number in numbers:
        total += number

    return total

num_list = [100, 20, 30, 50, 5323, 3321, 22, 56, 700, 90, 10]

result = sum_numbers(num_list)
print(result)



# დავალება9.3

gl_str = "Global"

def get_local_string(): 
    gl_str = "Local"  
    return gl_str

print(get_local_string())

# დავალება9.4

def digit_sum(number):
    if number == 0:
        return 0
    return number % 10 + digit_sum(number // 10)

print(digit_sum(12345))


# დავალება9.5

def reverse_string(text):
    if len(text) <= 1:
        return text
    return reverse_string(text[1:]) + text[0]

print(reverse_string("Hello"))