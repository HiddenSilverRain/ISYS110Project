#Imports modules used
import pandas as pd
import random
from datetime import datetime

#Creates the date for the order
date = datetime.now()
fulldate = date.strftime("%m-%d-%Y")

#sets known values for later calculations
primerft = int(200)
paintft = int(350)
tax = float(1.06)
normaltax = float(0.06)
primercost = int(20)
paintcost = int(24)
#350 square feet per gallon of paint 200 square feet per gallon of primer was the average I found

#imports the paint colors csv file and creates a dictionary that can use a lookup
df = pd.read_csv("paintcolors.csv")
pdictionary = color_hex_dict = dict(zip(df["color"], df["hex"]))

#Asks for customer information
fname = input("What is your first name? ")
lname = input("What is your last name? ")
phone = input("What is your phone number? ")
email = input("What is your email? ")

#Assigns the customer a random customer ID and creates the name for the invoice
customerid = random.randint(1, 1000)
invoice1 = (lname, "-", fulldate)
invoice2 = " ".join(invoice1)
invoicefile = invoice2.replace(" ", "")

#Prints the color list and asks to user to pick from the colors
print("Hello,", fname, "Please choose from the following colors\n", df['color'].to_string(index=False))
colorchoice = input("\nEnter the name of your color choice: ")

#Prints the hex value for the color choice
print("The hex value for the chosen color is:", pdictionary.get(colorchoice))

#Asks user for room dimensions and calculates the square footage
height = input("\nEnter the number value of height of your room (1,2,3, etc): ")
height = float(height)
width = input("Enter the number value of the width of your room (1,2,3, etc): ")
width = float(width)
area = width * height

#Makes calculations given the dimensions given by the customer
primervol = area / primerft
paintvol = area / paintft

#Gallons are rounded to the closest full gallon
paintvol = round(paintvol)
primervol = round(primervol)

#Rounds the calculated numbers to the closest cent
primerprice = round(primervol * primercost, 2)
paintprice = round(paintvol * paintcost, 2) 
subtotal = round(paintprice + primerprice, 2)
total = round(subtotal * tax, 2)
singletax = round(normaltax * subtotal, 2)

#Prints the square footage of the room
print("\nThe square footage of this room is", area)
print("This room needs:", primervol , "gallons of primer and", paintvol, "gallons of paint.\n")

#Prints a receipt
print("Customer number:", customerid, "\nRoom Height:", height, "\nRoom Width:", width, "\nTotal area:", area, "\nNumber of paint gallons:", paintvol,"\n", colorchoice, "paint price: $", paintprice,"\nNumber of primer gallons:", primervol, "\nPrimer price: $", primerprice,"\nSubtotal: $", subtotal, "\nTax: $", singletax, "\nTotal: $", total)

#Creates the customer file
customerfile = [
    {"Customer Number": customerid},
    {"First Name": fname},
    {"Last Name": lname},
    {"Phone Number": phone},
    {"Email Address": email},
    {"Room Height": height},
    {"Room Width": width},
    {"Area": area},
    {"Paint Color": colorchoice},
    {"Paint Gallons": paintvol},
    {"Paint Price": paintprice},
    {"Primer Gallons": primervol},
    {"Primer Price": primerprice},
    {"Subtotal": subtotal},
    {"Tax": singletax},
    {"Total": total}
]


#Converts the file into a data frame and exports it to a csv
customerinfo = pd.Series(customerfile)
invoicename = invoicefile + '.csv'
customerinfo.to_csv(invoicename, index=False)