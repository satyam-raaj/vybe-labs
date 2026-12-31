s = input("Enter a string: ")

ch = input("Enter character to find its frequency: ")
print("Frequency of", ch, "=", s.count(ch))

old = input("Enter character to replace: ")
new = input("Enter new character: ")
print("After replacement:", s.replace(old, new))

ch = input("Enter character to remove first occurrence: ")
pos = s.find(ch)

if pos != -1:
    s1 = s[:pos] + s[pos + 1:]
    print("After removing first occurrence:", s1)
else:
    print("Character not found")

ch = input("Enter character to remove completely: ")
s2 =s.replace(ch, "")

print("After removing all occurrences:", s2)