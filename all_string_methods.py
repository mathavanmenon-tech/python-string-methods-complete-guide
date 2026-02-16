
"""
File Name: all_string_methods.py
Description: Complete Python String Methods with Examples
Author: Mathavan
Python Version: 3.x
"""

print("========== PYTHON STRING METHODS ==========
")

text = "Hello World 123"
name = "mathavan"
spaces = "   Mathavan   "
csv = "apple,banana,orange"
multiline = "Hello\nWorld"


# 1. capitalize()
print("1.capitalize():", name.capitalize())

# 2. casefold()
print("2.casefold():", "HELLO".casefold())

# 3. center()
print("3.center():", name.center(20, "-"))

# 4. count()
print("4.count():", text.count("o"))

# 5. encode()
print("5.encode():", text.encode())

# 6. endswith()
print("6.endswith():", text.endswith("123"))

# 7. expandtabs()
tab_text = "H\te\tl\tl\to"
print("7.expandtabs():", tab_text.expandtabs(4))

# 8. find()
print("8.find():", text.find("World"))

# 9. format()
print("9.format():", "My name is {}".format("Mathavan"))

# 10. format_map()
data = {"name": "Mathavan"}
print("10.format_map():", "My name is {name}".format_map(data))

# 11. index()
print("11.index():", text.index("World"))

# 12. isalnum()
print("12.isalnum():", "Hello123".isalnum())

# 13. isalpha()
print("13.isalpha():", "Hello".isalpha())

# 14. isascii()
print("14.isascii():", "Hello".isascii())

# 15. isdecimal()
print("15.isdecimal():", "123".isdecimal())

# 16. isdigit()
print("16.isdigit():", "123".isdigit())

# 17. isidentifier()
print("17.isidentifier():", "variable_name".isidentifier())

# 18. islower()
print("18.islower():", "hello".islower())

# 19. isnumeric()
print("19.isnumeric():", "123".isnumeric())

# 20. isprintable()
print("20.isprintable():", "Hello".isprintable())

# 21. isspace()
print("21.isspace():", "   ".isspace())

# 22. istitle()
print("22.istitle():", "Hello World".istitle())

# 23. isupper()
print("23.isupper():", "HELLO".isupper())

# 24. join()
words = ["Hello", "World"]
print("24.join():", " ".join(words))

# 25. ljust()
print("25.ljust():", name.ljust(15, "*"))

# 26. lower()
print("26.lower():", "HELLO".lower())

# 27. lstrip()
print("27.lstrip():", spaces.lstrip())

# 28. maketrans() + translate()
table = str.maketrans("m", "M")
print("28.translate():", name.translate(table))

# 29. partition()
print("29.partition():", text.partition("World"))

# 30. replace()
print("30.replace():", text.replace("World", "Python"))

# 31. rfind()
print("31.rfind():", text.rfind("o"))

# 32. rindex()
print("32.rindex():", text.rindex("o"))

# 33. rjust()
print("33.rjust():", name.rjust(15, "-"))

# 34. rpartition()
print("34.rpartition():", text.rpartition(" "))

# 35. rsplit()
print("35.rsplit():", text.rsplit(" ", 1))

# 36. rstrip()
print("36.rstrip():", spaces.rstrip())

# 37. split()
print("37.split():", text.split(" "))

# 38. splitlines()
print("38.splitlines():", multiline.splitlines())

# 39. startswith()
print("39.startswith():", text.startswith("Hello"))

# 40. strip()
print("40.strip():", spaces.strip())

# 41. swapcase()
print("41.swapcase():", "Hello World".swapcase())

# 42. title()
print("42.title():", "hello world".title())

# 43. upper()
print("43.upper():", "hello".upper())

# 44. zfill()
print("44.zfill():", "123".zfill(6))

print("
========== END ==========")
