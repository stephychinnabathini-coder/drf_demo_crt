#decorators=taking external parameter function and giving into internal function and also adding some more lines(ex-print statements)
import numbers


def message_decorator(func):
    def wrapper():
        print("Hi Chethana Laxmi")
        func()
        print("Good Morning")
    return wrapper

@message_decorator
def greet():
    print("Hello How are you?")


if __name__ == "__main__":
    greet()



#program to print all even and odd numbers in a list using decorators
def find_even(func):
    def wrapper():
        numbers=func()
        print("Even Numbers")
        for i in numbers:
            if i % 2 == 0:
                print(f"{i} is Even")
        return numbers
    return wrapper

def find_odd(func):
    def wrapper():
        numbers = func()
        print("Odd Numbers")
        for i in numbers:
            if i % 2 != 0:
                print(f"{i} is Odd")
        return numbers
    return wrapper

@find_odd
@find_even
def main():
    """
    take 10 numbers as input from the list
    """
    return [1,2,3,4,5,6,7,8,9,10,7,7,7,8,9,7,9]

if __name__ == "__main__":
    main()


#program to find the occurrence of a number in a given list,create one decorator to count the sum of occurred number
def find_numbers(func):
    """
    this function will return the list of the target element and the decorator will find the sum
    :param func:
    :return:
    """
    def wrapper(numbers, target):
        count = numbers.count(target)
        total_sum = count * target
        print(f"Number {target} occurred {count} times")
        print(f"Sum of all occurrences = {total_sum}")
        return func(numbers, target)
    return wrapper

@find_numbers
def find_occurrence(numbers, target):
    return numbers.count(target)


if __name__ == "__main__":
    numbers = [2, 3, 4, 2, 5, 2, 3, 2]
    target_number = 2
    result = find_occurrence(numbers, target_number)
    print(f"Final occurrence count returned: {result}")