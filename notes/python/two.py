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

temp = float(input("Temperature in Celsius: "))
rain = str(input("Will it rain?: "))
if rain == "yes":
    print("Don't forget your umbrella!")
if temp >= 20:
    print("Wear jeans and a T-shirt")
if 20 > temp >= 10:
    print("Wear jeans and a T-shirt")
    print("I recommend a jumper as well")
if 10 > temp >= 5:
    print("Wear jeans and a T-shirt")
    print("I recommend a jumper as well")
    print("Take a jacket with you")
if temp < 5:
    print("Wear jeans and a T-shirt")
    print("I recommend a jumper as well")
    print("Take a jacket with you")
    print("Make it a warm coat, actually")
    print("I think gloves are in order")

