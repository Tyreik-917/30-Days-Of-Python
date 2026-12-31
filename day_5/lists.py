import sys
sys.path.append('..')
from data.countries import countries

lst = list()
lst = [1,2,3,4,5,6,7,8,9,10]

print(len(lst))
print(lst[0], lst[(len(lst) - 1)//2], lst[len(lst)-1])

mixed_data_types = ["Tyreik Rogers", 20, "5'4", "single", "New York"]
it_companies = ["Facebook", "Google", "Microsoft", "Apple", "IBM", "Oracle", "Amazon"]

print(it_companies)
print(len(it_companies))
print(it_companies[0], it_companies[(len(it_companies) - 1)//2], it_companies[len(it_companies)-1])
it_companies[0] = "Meta"
print(it_companies)
it_companies.insert((len(it_companies) - 1)//2, "Nvidia")
print(it_companies)
it_companies[0] = it_companies[0].upper()
print(it_companies)
print("#; ".join(it_companies))
print("Amazon" in it_companies)
#it_companies.sort(reverse=True)
#print(it_companies)
print(it_companies[3:])
print(it_companies[:len(it_companies)-3])
print(it_companies[:(len(it_companies) - 1)//2] + it_companies[(len(it_companies) - 1)//2 + 1:])
del it_companies[0]
print(it_companies)

del it_companies[(len(it_companies) - 1)//2]
print(it_companies)

del it_companies[len(it_companies) -1 ]
print(it_companies)

it_companies.clear()
print(it_companies)

front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux']
back_end = ['Node','Express', 'MongoDB']

full_stack = front_end + back_end
print(full_stack)

full_stack+=["Python", "SQL"]
print(full_stack)

ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]
ages.sort()
print(ages[0], ages[len(ages)-1])
print(ages[(len(ages)-1)//2])
print(max(ages) - min(ages))
avg = sum(ages)/len(ages)
print(abs(min(ages) - avg) - abs(max(ages) - avg))

print(countries[(len(countries)-1)//2])
print(len(countries))
first, second = countries[:(len(countries)-1)//2 + 1], countries[(len(countries)-1)//2 + 1:]
lst = ['China', 'Russia', 'USA', 'Finland', 'Sweden', 'Norway', 'Denmark']
lst1, lst2, lst3, *lstn = lst
print(lstn)