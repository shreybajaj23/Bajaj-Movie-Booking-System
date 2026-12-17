#movie ticket booking system 

print("Welcome to the Movie Ticket Booking System")

available_movies = ("Avengers" , "Endgame" , "Doomsday")

print("\nAvailable Movies :")

for i in range(len(available_movies)) :
    print(f"{i+1}) {available_movies[i]}")

choice = int(input("\n Enter The Number of Movie You Want To Watch :"))   

if choice >= 1 and choice <= len(available_movies):
    print(f"you have selected {available_movies[choice-1]}")

else :
    print("Invalid choice . Please Select A Valid Movie Number")

tickets = int(input("Enter the number of tickets you want to book :"))

if tickets > 0 :
    print(f"you have selected {tickets} tickets for {available_movies[choice-1]}")

else :
    print("invalid number of tickets")

ticket_price = (200,300,400)

print(f"The price of tickets for {available_movies[choice-1]} is {ticket_price[choice-1]} per tickt")

print("We Have A Special Discount offer on the basis of age groups . condition - all tickets should lie in same age group")

customer_age = int(input("enter your age :"))

if customer_age < 18 :
    discount =  ticket_price[choice-1]*30/100

elif customer_age > 60 :
    discount = ticket_price[choice-1]*20/100

else :
    discount = 0

final_price = ticket_price[choice-1] - discount 

print(f"Final Price Per Ticket : {final_price}")

print(f"Total Amount To Be Paid : {final_price*tickets}")  



customer_name = input("Enter Your Name :")


print(f"\nBooking Details for {customer_name}:")

print(f"Movie Name : {available_movies[choice-1]}")
print(f"Number of Tickets : {tickets}")
print(f"Total Amount : {final_price*tickets}")
print("Thank You For Booking With Us. Enjoy Your Movie!")
print("One Food Item Is Free After Booking Tickets . You Can Choose From Below ")

food_items = ("burger" , "pizza" , "pasta") 

print("\nAvailable Food Items :")

for i in range(len(food_items)) :
    print(f"{i+1}) {food_items[i]}")

food_choice = int(input("enter the number of food item you want to order :")) 

if food_choice > 1 and food_choice <= len(food_items):
    print(f"you have selected {food_items[food_choice-1]}")

else :
    print("Invalid Choice")

print("Here Is Your Food Item : " ,food_items[food_choice-1] )
print("Have A Great Time Watching The Movie !")  








