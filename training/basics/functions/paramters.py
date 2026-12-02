def sum_with_offset(offset, *numbers):
    result = offset
    for number in numbers:
        result += number # identisch zu result = result + number
    return result

def main():
    print(sum_with_offset(42, 1, 3, -9, 55))


if __name__ == '__main__':
    main()