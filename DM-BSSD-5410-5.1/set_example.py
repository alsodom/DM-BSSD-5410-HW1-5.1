numbers = set()
evens = set()
threes = set()



for i in range(20):
    numbers.add(i)
    if i % 2 == 0:
        evens.add(i)
    if i % 3 == 0:
        threes.add(i)
odds = numbers - evens
evens.discard(0)


print(len(evens))
print("Popped val:", evens.pop())
print(len(evens))
evens.clear()
print(len(evens))



#print(evens.intersection(threes))

#print("Do odds and evens have zero common elements?")
#print(odds.isdisjoint(evens))  #true

#print('Is every element in odds found in numbers?')
#print(odds.isdisjoint(numbers))  #true

#print("Is it ture that numbers contains every element in these sets?")
#print(numbers.issuperset(threes & odds))

#print("is it true that evens and odds together are all numbers?")
#print(numbers == odds.union(evens))  #false because removed 0

#print("What about if I include the set containing just 0?")
#print(numbers == odds.union(evens.union({0}))) #true



#print("All:", numbers)
#print("Evens:", evens)
#print("Odds:", numbers - evens)
#print("Mult. 3:", threes)


#print(threes-evens)
#print(threes-(threes - evens))

#print (threes | evens)
