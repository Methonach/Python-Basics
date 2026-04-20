# default arguments =  a default value for certain parameters default 
#                     is used when that argument is omitted  make you   function more flexible, reduces of arguments 1. positional , 2. Default , 3. Keyword, 4.arbitrary 


# def net_price(list_price, discount = 0.00, tax = 0.05):
#     return list_price * (1 - discount) * (1 + tax)

# print(net_price(100, 0.1, 0.05))




import time 

def count (end, start=0): 
    for  x in range (start, end+1):
        print(x)
        time.sleep(1)
    print("Done!")
count(10,2)





