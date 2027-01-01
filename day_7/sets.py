# sets
it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}
A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}
age = [22, 19, 24, 25, 26, 24, 25, 24]

print(len(it_companies))
it_companies.add('Twitter')
print(it_companies)
it_companies.update(['Bloomberg', 'Datadog', 'MongoDB'])
print(it_companies)
it_companies.remove('Facebook')
print(it_companies)
it_companies.discard('Google')
print(it_companies)

print(A.union(B))
print(A.intersection(B))
print(A.issubset(B))
print(A.isdisjoint(B))
print(A.union(B), B.union(A))
print(A.symmetric_difference(B))
del A
del B

age_st = set(age)
print(len(age),len(age_st))

phrase = "I am a teacher and I love to inspire and teach people."

phrase_st = set(phrase.split())
print(len(phrase_st))
print("Day 7 complete")