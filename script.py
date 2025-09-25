#a = 18
#b = 16

# ==, 1+, >, <, >=. <=
# take

#print(a > b)

# logical operators
# not: reverses the boolean value. So True becomes False,
# or False becomes True

#is_raining = bool(input("Is it raining?: Leave blank for false. Type Something for True: "))

#is_not_raining = not is_raining

# print(f"Is it not raining:{is_not_raining}?)

# and operators works on 2 boolean values

is_raining = True
is_sunny = True

is_rainbow = is_raining and is_sunny

#[and] truth table(a and b)
#           a      b      result
#            T     F        T
#            T     F        F
#            F     T        F
#            F     F        F
# sort of like multiplying where 1 is T and 0 is F


# or operator works on 2 boolean values

over_18 = False
has_good_grades = True

discount = over_18 or  has_good_grades
print(discount)

# [or] truth table (a or b)
#        a     b       result
#        T     T        T
#        T     F        T
#        F     T        T
#        F     F        F

# [not] truth table
#         a (not a )
#         T     F
#         F     T

print()
print("CHALLENGE 2: WEATHER ADVISOR")
print("-" * 40)
print("Create a program that gives clothing advice based on weather conditions.")
print("Rules:")
print("  If temperature > 75 AND not raining: 'Wear shorts and a t-shirt!'")
print("  If temperature <= 32 OR snowing: 'Wear a heavy coat and boots!'")
print("  Otherwise: 'Dress comfortably!'")
print()

temperature= 80
is_raining = False
is_snowing = True
if temperature > 75 and not is_raining:
    print("Wear shorts and a t-shirt!")
else:
    if temperature <= 32 or is_snowing:
        print("Wear a heavy coat and boots!")
    else:
        print("Dress comfortably!")