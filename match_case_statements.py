# Match-case statement (switch): An alternative to using many 'elif' statements 
#                                Execute some code if a value matches a 'case'
#                                Benefits: cleaner and syntax is more readable



def day_of_week(day):
    if day == 1:
        return "It is Sunday "
    elif day == 2:
        return "It is Monday"
    elif day == 3:
        return "It is Tuesday"
    elif day == 4:
        return "It is Wednesday"
    elif day ==5:
        return "It is Thursday" 
    elif day == 6:
        return "It is Saturday" 
    else:
        return " Not a vaid day " 
    
print(day_of_week(1))


#============Use Case ==============================

def day_of_week(day):
    match day:
        case   1:
            return "It is Sunday "
        case   2:
            return "It is Monday"
        case 3:
            return "It is Tuesday"
        case 4:
            return "It is Wednesday"
        case 5:
            return "It is Thursday" 
        case 6:
            return "It is Saturday" 
        case _:
            return " Not a vaid day " 
    
print(day_of_week("k"))


#=========================================

def is_weeked(day):
    match day: 
        case "Sunday":
            return False
        case "Monday":
            return True
        case "Tuesday":
            return False
        case "Wednesday":
            return True
        case "Thursday":
            return False
        case "Friday":
            return True
        case "Saturday" :
            return False
print(is_weeked("Monday"))



#================== case ============================

def is_weeked(day):
    match day:
        case "Saturday" | "Sunday":
            return True
        case "Monday" | "Tuesday" | "Wednesday" | "Thursday" | "Friday":
            return  False
        case _:
            return False
print(is_weeked("Friday"))


