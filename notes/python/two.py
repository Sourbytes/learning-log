# # # print("Hi there!")
# # # print ("Row, row, row your boat,")
# # # print("Gently down the stream.")
# # # print("Merrily, merrily, merrily, merrily,")
# # # print("Life is but a dream.")

# # name = input()
# # print ("hi" + name)

# word = input("Please type in a word: ")
# print(word)

# word = input("And another word: ")
# print(word)

# word = "third"
# print(word)
# day_s = int(input("How many days"))
# sec = (day_s*(24*60*60))
# print("Seconds in that many days:", sec)
# daily= ((4*2.5+28.5))
# print (f"weekly: {daily} euros")


# time = float(input("How many times a week do you eat at the student cafeteria? "))
# price = float(input("The price of a typical student lunch? "))
# groceries=  float(input("How much money do you spend on groceries in a week? "))
# daily= ((time*price+groceries)/7)
# weekly=(time*price+groceries)

# print ("How many times a week do you eat at the student cafeteria?", time)
# print ("The price of a typical student lunch?", price)
# print ("How much money do you spend on groceries in a week?", groceries)
# print ()
# print ("Average food expenditure:")
# print (f"daily: {daily} euros")
# print (f"weekly: {weekly} euros")

# name = (input("Your name please: "))
# if name == "Jerry" or name == "jerry":
#     print ("Next please!")
# else:
#     x = int(input("How many portions of soup?"))
#     print ("How many portions of soup?", x)
#     print ("The total cost is", x*5.90)
#     print("Next please!")

# a = 3
# condition = a < 5
# print(condition)

# temp = float(input("temperature in degrees Fahrenheit:"))
# c = (temp-32)*(5/9)
# print(f"{temp} degrees Fahrenheit equals {c} degrees Celsius")
# if c < 0:
#     print("Brr! It's cold in here!")  

# temp = float(input("Temperature in Celsius: "))
# rain = str(input("Will it rain?: "))
# if rain == "yes":
#     print("Don't forget your umbrella!")
# if temp >= 20:
#     print("Wear jeans and a T-shirt")
# if 20 > temp >= 10:
#     print("Wear jeans and a T-shirt")
#     print("I recommend a jumper as well")
# if 10 > temp >= 5:
#     print("Wear jeans and a T-shirt")
#     print("I recommend a jumper as well")
#     print("Take a jacket with you")
# if temp < 5:
#     print("Wear jeans and a T-shirt")
#     print("I recommend a jumper as well")
#     print("Take a jacket with you")
#     print("Make it a warm coat, actually")
#     print("I think gloves are in order")


# number = int(input("Please type in a number: "))
# if number>100:
#     print("The number was greater than one hundred")
#     number = number - 100
#     print("Now its value has decreased by one hundred")
#     print("Its value is now", number)
#     print(number,"must be my lucky number!")
# else:
#     print(number,"must be my lucky number!")
# print("Have a nice day!")

# x = float(input("Please type in a number: "))
# print ("Integer part:",int(x))
# print ("Decimal part:",(x-int(x)))

# if 6/3 == 0b10:
#     print(True)
# else:
#     print("try another way")

# name1=(input("Name of the person: "))
# age1=(int(input(f"age of {name1}: ")))
# name2=(input("Name of the person: "))
# age2=(int(input(f"age of {name2}: ")))
# if age1>age2:
#     print(f"The elder is {name1}")
# elif age2>age1:
#     print(f"The elder is {name2}")
# else:
#     print(f"{name1} and {name2} are the same age")


# while True:
#     number = int(input("Please type in a number, -1 to quit: "))
#     if number == -1:
#         break

#     print(number ** 2)

# print("Thanks and bye!")

# while True:
#     print("hi")
#     ans = input("Shall we continue? ")
#     if ans == "no":
#         print("okay then")
#         break

# from math import sqrt
# # Write your solution here
# while True:
#     n = int(input("Please type in a number: "))
#     if n < 0:
#         print("Invalid number")
#         break
#     elif n == 0:
#         print("Exiting...")
#         break
#     else:
#         print(sqrt(n))

# number = 5
# print("Countdown!")
# while True:
#   print(number)
#   number = number - 1
#   if number == 0:
#     break

# print("Now!")
# pas = input("Password: ")
# while True:    
#     pas_rep = input("Repeat password: ")
#     if pas == pas_rep:
#         print("User account created!")
#         break
#     else:
#         print("They do not match!")

# attempts = 0
# pwd = "4321" 
# while True:    
#     pin = input("PIN: ")
#     attempts = attempts + 1
#     if pwd == pin and attempts == 1 :
#         print("Correct! It only took you one single attempt!")
#         break
#     elif pwd == pin and attempts != 1 :
#         print(f"Correct! It took you {attempts} attempts")
#         break
#     else:
#         print("Wrong")


# year = int (input("Year:"))
# year1 = year
# while True:
#     year = year + 1
#     if year % 4 == 0 and year % 100 != 0 or year % 400 ==0:
#         year2 = year
#         print(f"The next leap year after {year1} is {year2}")
#         break



    

# print('Please type in integer numbers. Type in 0 to finish.')
# while True:
#     x=int(input("Number:"))

# story = ""
# last_word = ""
# while True:
#     word = str(input("Please type in a word: "))
#     if word == "end" or word == last_word:
#         print(story)
#         break
#     story = story + word + " "
#     last_word = word

total = 0
attempts = 0
num_positive = 0
num_negative = 0
avg = 0
while True:
    num = int(input("Number:"))
    if num == 0:

        break
    attempts = attempts + 1
    if num < 0:
        num_negative = num_negative + 1
    elif num > 0:
        num_positive = num_positive + 1
    total = total + num
    avg = total/attempts

    print("Please type in integer numbers. Type in 0 to finish.")
    print(f"Numbers typed in {attempts}")
    print(f"The sum of the numbers is {total}")
    print(f"The mean of the numbers is {avg}")
    print(f"Positive numbers {num_positive}")
    print(f"Negative numbers {num_negative}")
