s1, s2, s3, s4 = "Thirty", "Days", "Of", "Python"
full_string = s1 + " " + s2 + " " + s3 + " " + s4
print(full_string)

s1, s2, s3 = "Coding", "For", "All"
full_string = s1 + " " + s2 + " " + s3
print(full_string)

company = "Coding For All"
print(company)
print(len(company))
print(company.upper())
print(company.lower())
print(company.capitalize().title().swapcase())
print(company[7:])
print(company.index("Coding") != -1)
print("Python", company[7:])
print("Python for Everyone".replace("Everyone","All"))
print(company.split(" "))
print("Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon".split(","))
print(company[0])
print(company[len(company)-1])
print(company[10])
print("Python For Everyone".split(" ")[0][0] + "Python For Everyone".split(" ")[1][0] + "Python For Everyone".split(" ")[2][0])
print(company.split(" ")[0][0] + company.split(" ")[1][0] + company.split(" ")[2][0])
print(company.index("C"))
print(company.index("F"))
print("Coding For All People".rfind("l"))
print('You cannot end a sentence with because because because is a conjunction'.find("because"))
print('You cannot end a sentence with because because because is a conjunction'.rindex("because"))
phase = 'You cannot end a sentence with because because because is a conjunction'
print(phase[0:phase.index("because")] + phase[phase.rindex("because") + len("because"):])
print(phase.index("because"))
print("Coding For All".startswith("Coding"))
print("Coding For All".endswith("Coding"))
print('   Coding For All      '[3:].rstrip())
libraries = ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']
print(" ".join(libraries))
print("I am enjoying this challenge.\nI just wonder what is next.")
print("Name\tAge\tCountry\tCity\t\nAsabeneh\t250\tFinland\tHelsinki")
radius = 10
area = radius ** 2 * 3.14 
print("radius = %d\n area = 3.14 * radius **2\n The area of a circle with radius %d is %d meters square" %(radius, radius, area))
a, b = 8,6
print("%d + %d = %d" %(a, b, a + b))
print("%d - %d = %d" %(a, b, a - b))
print("%d * %d = %d" %(a, b, a * b))
print("%d / %d = %f" %(a, b, a / b))
print("%d %% %d = %d" %(a, b, a % b))
print("%d // %d = %d" %(a, b, a // b))
print("%d ** %d = %d" %(a, b, a ** b))
