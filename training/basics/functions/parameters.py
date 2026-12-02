def sum_with_offset(offset, *numbers):
    result = offset
    for number in numbers:
        result += number # identisch zu result = result + number
    return result

def demo(**kwargs):
    print(kwargs)

def default_values(name, age=42):
    print(name + ' is ' + str(age) + ' years old')

def main():
    default_values('Hugo')
if __name__ == '__main__':
    main()