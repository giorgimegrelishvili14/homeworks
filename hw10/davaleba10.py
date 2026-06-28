# დავალება 10.1

def group_lists(list1, list2):
    return [str(item) for item in zip(list1, list2)]



# დავალება 10.2 

from functools import reduce

def multiply_numbers(numbers):
    try:
        if not isinstance(numbers, list):
            raise TypeError("პარამეტრი უნდა იყოს სია (list)")

        return reduce(lambda x, y: x * y, numbers)

    except TypeError as e:
        return f"შეცდომა: {e}"
    

    

# დავალება 10.3


odd_numbers = lambda numbers: list(filter(lambda x: x % 2 != 0, numbers))


# დავალება 10.4

def filter_by_ending(words, ending):
    try:
        if not isinstance(words, list) or not isinstance(ending, str):
            raise TypeError

        return list(filter(lambda word: word.endswith(ending), words))

    except TypeError:
        return "შეცდომა: პირველი პარამეტრი უნდა იყოს სია, ხოლო მეორე - სტრიქონი."
    except Exception as e:
        return f"მოხდა შეცდომა: {e}"