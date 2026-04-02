lst = ['Rose' , 'Poppy', 'Daisy', 'Daffodil']

print("Length of list", len(lst))# 4
print("First Element", lst[0])
print("Last Element", lst[-1])

lst.append('Hibicsus')
print("Updated list", lst)

lst.remove('Daffodil')
print("Updated list", lst)

lst.sort()
print("Shorted list", lst)

lst.pop(1)
print("Updated list", lst)

lst.reverse()
print("Reversed list", lst)

print("Maltiplication on list", lst*3)

lst = lst[:3]
print("Sliced list", lst)

lst.clear()
print("Updated list", lst)