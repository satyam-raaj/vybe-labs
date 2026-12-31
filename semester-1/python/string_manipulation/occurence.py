def find_occurrences(s1, s2):

    result = []

    for i in range(len(s1) - len(s2) + 1):
        if s1[i:i+len(s2)] == s2: 
            result.append(i)

    if result == []: 
        return -1   
    else:
        return result

s1 = input("Enter first string: ")
s2 = input("Enter second string from first string: ")

print("Occurrences found at:", find_occurrences (s1, s2))