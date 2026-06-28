# დავალება8.1

def fibonacci(n):
    a, b = 0, 1

    for _ in range(n):
        print(a, end=" ")
        a, b = b, a + b


# დავალება8.2

def are_anagrams(str1, str2):
    return sorted(str1.lower()) == sorted(str2.lower())



# დავალება8.3  

def factorial(n):
    result = 1

    for i in range(1, n + 1):
        result *= i

    return result


# დავალება8.4

def count_char(text, char):
    count = 0

    for i in text:
        if i == char:
            count += 1

    return count
