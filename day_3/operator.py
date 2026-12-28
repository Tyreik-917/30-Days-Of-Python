age = 20
height = 180
var = 1 + 1j

b = int(input("Enter base: "))
h = int(input("Enter height: "))

total = 0.5 * b * h
print("The area of the triangle is", total)

a = int(input("Enter side a: "))
b = int(input("Enter side b: "))
c = int(input("Enter side c: "))

perimeter = a + b + c
print("The perimeter of the triangle is", perimeter)

length = int(input("Enter length: "))
width = int(input("Enter width: "))

area = length * width
perimeter = 2 * (length + width)

radius = int(input("Enter radius: "))

area = 3.14 * radius ** 2
c = 2 * 3.14 * radius

m_two = (10 - 2)/(6 - 2)
distance = (2-2)**2 + (10-6)**2



y_intercept = (0 + 2)/2
x_intercept = 2*0 - 2
m_one = (0 - x_intercept)/(y_intercept - 0)

m_diff = m_one - m_two

a,b,c = 1, 6, 9
x_one = ((-1 * b) + (((b**2)-(4*a*c))**0.5)) / (2 * a)
x_two = ((-1 * b) - (((b**2)-(4*a*c))**0.5)) / (2 * a)

print(len('python') > len('dragon'))

print('on' in 'python' and 'on' in 'dragon')

print("jargon" in "I hope this course is not full of jargon.")

print(not 'on' in 'python' and 'on' in 'dragon')

str_length = len("python")
str_length = float(str_length)
str_length = str(str_length)

num = int(input("Enter a number: "))
is_even = num % 2 == 0

print(7 // 3 == int(2.7))
print('10' == 10)
print(int(float('9.8')) == 10)

hours = int(input("Enter hours: "))
rate = int(input("Enter rate per hour: "))

earnings = hours * rate
print("Your weekly earning is", earnings)

years = int(input("Enter number of years you have lived: "))
sec = 365 * 24 * 60 * 60 * years
print("You have lived for", sec, "seconds")

start = 1
print(start, start**0, start**1, start**2, start**3)
start+=1
print(start, start**0, start**1, start**2, start**3)
start+=1
print(start, start**0, start**1, start**2, start**3)
start+=1
print(start, start**0, start**1, start**2, start**3)
start+=1
print(start, start**0, start**1, start**2, start**3)