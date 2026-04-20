#  keyword arguments = an argument preceded by an identifier helpe with readability
#                      order of argument  dond't matter 
#                      1. positional 2. defult 3. KeyWord 4. arbitrary   





# def hello(greeting, title, first, last):
#     print(f"{greeting} {title} {first} {last}")

# hello("Hello", title="Mr", last="Sqatejvfk", first="gfkak" ) 



def get_phone(Country, area, first, last): 
    return(f"{Country}-{area}-{first}-{last}")

phone_num = get_phone(Country=1, area=123, first=456, last=8990)

print(phone_num)


