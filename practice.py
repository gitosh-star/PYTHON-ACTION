# Boda boda trips?
trip_cost = 150
number_of_trips = 3 

total = trip_cost * number_of_trips

print(f"Total cost: KES {total}")

#Four friends spliting the bill
bill = 2350
friends = 4

shares = bill / friends
whole_share = bill // friends
remainder = bill % friends

print(f"Equal share: {shares}")
print(f"whole: {whole_share}")
print(f"Rem: {remainder}")

#Packing chapatis
chapati = 47
bag_capacity =6

full_bags = chapati//bag_capacity
leftover = chapati % bag_capacity

print(f"full bags: {full_bags}")
print(f"leftovers: {leftover}")

# compound intrest
principal = 1000
rate = 0.10
years = 3

amount = principal * (1 + rate)**years
print(f"Final amount: KES {amount:.2f}")

# converting minutes to hours
minutes = 135
hours = minutes//60
remaining_minutes = minutes % 60

Duration = print(f" {hours}hours :{remaining_minutes}minutes")                             

#Question 10: Operator precedence
result_1 = 10 + 4 * 2 ** 2
result_2 = (10 + 4) * 2 ** 2

print(result_1)
print(result_2) 
#python follows this orders

# STRING METHOD
name = " kAMAU wanjiru "
print("Original_length:", len(name))

cleaned_name = name.strip().title()

print(f"cleaned name: {cleaned_name}")
print(f"cleaned len: {len(cleaned_name)}")

#Working with emails
email = "Amina.Otieno@LuxDevHQ.com"

email = email.lower()

print(email)
print(email.endswith(".com"))

position = email.find("@")
username = email[:position]

print(f"username: {username}")

#working with setences
sentence = "python is fun to work with and powerful"

count = sentence.count("python")
capitalized = sentence.replace("python", "Python")
words = sentence.split()

print(f"occurrence: {count}")
print(f"updated snts: {capitalized}")
print(f"words: {words}")
print(f"total words: {len(words)}")

#cleaning phone numbers'
phone = "0712 345 678"

clean_number = phone.replace(" ","")
print(clean_number)
print(clean_number.isdigit())

kenya_code = "+254" + clean_number[1:]
print(kenya_code)

words = ["data", "engineering", "cohort", "9"]

results = "-".join(words)
print(results)

# Mpesa mini project
#message = "QK7H2X9 Confirmed. Ksh1,250.00 sent to JOHN KAMAU 0712345678 on 2/12/26 at 7:15 PM. " \"New M-PESA balance is Ksh3,480.50. Transaction cost, Ksh13.00."

message = input("Enter your Mpesa message: ") # in regards to the input functions


#extracting transaction code
code = message[:message.find(" ")]

amount_start = message.find("Ksh") + 3
amount_end = message.find(" sent")
amount_text = message[amount_start:amount_end].replace(",","")
amount = float(amount_text) #Extracting the amount sent

# Extracting the recipient name
recipient_start = message.find("sent to ") + len("sent to")
recipient_end = message.find(" on ")
recipient_info = message[recipient_start:recipient_end]

phone_position = recipient_info.find(" 0")
recipient = recipient_info[:phone_position].strip().title()

#Extract balance and transaction cost
balance_start = message.find("balance is Ksh") + len("balance is Ksh")
balance_end =message.find(". Transaction cost")
balance_text = message[balance_start:balance_end].replace(",","")
balance = float(balance_text)

cost_start = message.find("Transaction cost, Ksh") + len("Transaction cost, KSH")
cost_end = message.find(".", cost_start)
cost = float(message[cost_start:cost_end])

#Calculate balance before transaction
before = balance + amount + cost

#Transaction cost percentage
percentage = round((cost / amount) * 100, 2)

#print summary
print(f"Code:   {code}")
print(f"Sent to:    {recipient}")
print(f"Amount:     KES {amount:,.2f}")
print(f"cost:       KES {cost:,.2f} ({percentage:.2f}%)")
print(f"Before:     KES {before:,.2f}")
print(f"After:      KES {balance:,.2f}")

message = input("Enter your Mpesa message: ")



