# dictionary = a collection of {key: value} pairs  ordered, changeable, and does not allow duplicates




capitals = {'USA': 'Washington DC', 'India': 'New Delhi', 'China':       'Beijing', 'Russia': 'Moscow'}


# print(capitals.get('India')) 


#capitals.update({'Germany': 'Berlin'}) 
#capitals.pop('Russia')
# capitals.popitem()
# capitals.clear()

# keys = capitals.keys()
# for key in capitals.keys():
#     print(key)
# values = capitals.values()
# for value in capitals.values():
#     print(value)

#print(capitals)


# items = capitals.items() 

for key, value in capitals.items():
    print(f"{key} : {value}")