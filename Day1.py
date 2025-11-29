# 1.Area or Perimeter
def area_or_perimeter(l , w):
    # return your answer
    if (l == w):
        area = l*w
    else:
        area = 2*(l+w)
    
    return area

print(area_or_perimeter(4, 4))   # square → area
# returns 16

print(area_or_perimeter(6, 10))   # rectangle → perimeter
#  returns 32

# 2.Leap Years
def is_leap_year(year):
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        return True
    else:
        return False

print(is_leap_year(2020)) 
# returns true

print(is_leap_year(1900))
# returns false  (divisible by 100 but not 400)

# 3.Even or Odd
def even_or_odd(number):
    if (number % 2 == 0):
        return "Even"
    else:
        return "Odd"

print(even_or_odd(4))
# "Even"

print(even_or_odd(7))
# "Odd"

# 4.Return Negative
def make_negative( number ):
    if (number < 0):
        return number
    elif(number >0):
        return -(number)
    else:
        return 0

print(make_negative(-3))
# -3

print(make_negative(0))
# 0
    
# 5.Convert Number to Reversed Array of Digits
def digitize(n):
    return [int(d) for d in str(abs(n))][::-1]

print(digitize(35231))
# [1, 3, 2, 5, 3]

print(digitize(0))
# [0]

