#a = input("a:")
#b = input("b:")
#c = a
#a = b
#b = c
#print("a:", a)
#print("b", b)
#print("Welcome to the company Name Generator.")
#a = input("Whats the name of the city you grew up in? :\n ")
#b = input("Whats the name of your pet? :\n ")
#print("Your company name could be:\n ", a + " " + b)
#print("Thank you for using the company Name Generator.")
#print(len(input("Please enter your name:\n ")))
#print("Hello" [4])
# number_of_2 = input("can i have a number?\n ")
# num1 = number_of_2[0]
# num2 = number_of_2[1]
# result = int(num1) + int(num2)
# print(result)
# height = input("can you give me your height in m?\n ")
# weight = input("can you give me your weight in kg?\n ")
# bmi = float(weight) / (float(height) ** 2)
# print(int(bmi)
# age = input("What is your current age?\n ")
# age_as_int = int(age)
# years_remaining = 85 - age_as_int
# days_remaining = years_remaining * 365
# weeks_remaining = years_remaining * 52
# months_remaining = years_remaining * 12
# there = f"You have {days_remaining} days, {weeks_remaining} weeks, and {months_remaining} months left."
# print(there)
print("Welcome to the tip calculator.")
bill = input("what is your total bill? $\n")
tip = input("what is the percentage of the tip? 10,12 or 15?\n")
persons = input("whats the total strength?")
tip_as_percent = float(tip) / 100
total_tip_amount = float(bill) * tip_as_percent
grand_total = float(bill) + total_tip_amount
per_person_costing = grand_total / int(persons)
print(f"each cadet pays: ${per_person_costing:.2f}")