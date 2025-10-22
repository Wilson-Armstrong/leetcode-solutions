
def myAtoi(s: str) -> int:
    print(f"Starting string: \"{s}\"")
    num = 0
    sign = 0 # -1: Negative, 0: not set, 1: positive
    bounds = [-2 ** 31, 2 ** 31 -1]
    
    while s:
        if s[0] == ' ' and sign == 0:
            s = s[1:]
            continue
        elif s[0] in ['+', '-'] and sign == 0:
            if s[0] == '+':
                sign = 1
            elif s[0] == '-':
                sign = -1
            s = s[1:]
            continue
        elif s[0] in ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']:
            if sign == 0:
                sign = 1
            num *= 10
            match s[0]:
                case '0':
                    num += 0
                case '1':
                    num += 1
                case '2':
                    num += 2
                case '3':
                    num += 3
                case '4':
                    num += 4
                case '5':
                    num += 5
                case '6':
                    num += 6
                case '7':
                    num += 7
                case '8':
                    num += 8
                case '9':
                    num += 9
            s = s[1:]
            continue
        else:
            break

    # Accounting for negative sign and rounding
    if sign == -1:
        num *= sign
    if num < bounds[0]:
        num = bounds[0]
    elif num > bounds[1]:
        num = bounds[1]

    return num

print(myAtoi(""))                    
print(myAtoi("0"))
print(myAtoi("1"))
print(myAtoi("99"))
print(myAtoi("-12"))
print(myAtoi(" + 413"))
print(myAtoi("1337c0d3"))