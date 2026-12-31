tpl = tuple()
tpl = ('anna', 'bob', 'cassy', 'dan', 'emma')

brothers = ('bob', 'dan')
sisters = ('anna', 'cassy', 'emma')
sibilngs = brothers + sisters
print(sibilngs)
print(len(sibilngs))
family = ("sammy", "danny") + sibilngs
print(family)

family_members = ("sis", "mom", "dad")
sister, *parents = family_members

fruits = ("apples", "pears")
vegetables = ("tomatos", "something")
animal_product = ("beef", "meat", "turkey")

food_stuff_tp = fruits + vegetables + animal_product
print(food_stuff_tp)
food_stuff_tp = list(food_stuff_tp)
print(food_stuff_tp)
#food_stuff_tp = food_stuff_tp[:(len(food_stuff_tp)-1)//2] + food_stuff_tp[(len(food_stuff_tp)-1)//2 + 1:]
#print(food_stuff_tp)
print(food_stuff_tp[3:])
food_stuff_tp.clear()
print(food_stuff_tp)
print("meat" in food_stuff_tp)
print( 'Estonia' in food_stuff_tp)
print( 'Iceland' in food_stuff_tp)