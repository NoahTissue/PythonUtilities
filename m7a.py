def bin(decimal_num):
    if decimal_num == 0:
        return "0"
    binary_str = ""
    while decimal_num > 0:
        remainder = decimal_num % 2
        binary_str = str(remainder) + binary_str
        decimal_num = decimal_num // 2
    return binary_str


def capitalize(input_string):
    exceptions = ('o', 'u', 's', 'n', 'd')
    string = input_string.lower().split()
    processed_string = []
    for word in string:
       if word and word[0] not in exceptions:
            processed_string.append(word[0].upper() + word[1:])
       else:
           processed_string.append(word)
    return " ".join(processed_string)


def partition(numbers, size):
    final_list = []
    for i in range(0, len(numbers), size):
        chunk = numbers[i:i+size]
        final_list.append(chunk)
    return final_list
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]