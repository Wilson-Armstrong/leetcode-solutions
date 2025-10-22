def isPalindrome(x: int) -> bool: 
    xStr = str(x)
    i = 0
    length = len(xStr)
    
    while i <= length / 2:
        if xStr[i] != xStr[length - 1 - i]:
            return False
        i += 1
        
    return True

print(f"Input: 121, Output: {isPalindrome(121)}")
print(f"Input: -121, Output: {isPalindrome(-121)}")
print(f"Input: 10, Output: {isPalindrome(10)}")