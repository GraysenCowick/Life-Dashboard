#Life dashboard

  #empty lists to set
user_add_accomplishment = []
user_add_meal = []
user_add_water_intake = []
user_add_workout = []
    













import time

print("Welcome to your life dashboard! ")
time.sleep(.75)

running = True 
while running: 
    
    
    #Random motavation list


    import random

    motavation = ["Keep going!", "You got this!", "Nice work!", "Way to go!"]

    user_motavation = random.choice(motavation)
    
    
    
    
    
    
    
    print("Please select one of the following: ")
    time.sleep(.75)
    print("1. Add workout")
    time.sleep(.75)

    print("2. Add Meal")
    time.sleep(.75)

    print("3. Add water intake")
    time.sleep(.75)

    print("4. Add accomplishment")
    time.sleep(.75)

    print("5. View my hard work! ")
    time.sleep(.75)

    print("6. Save and quit")
    time.sleep(.75)

  



    user_choice = input("Selection: ")

    if user_choice == "1":
        time.sleep(.75)
        workout = input("Please describe your workout: ")
        user_add_workout.append(workout)
        time.sleep(.75)
        print("Logged!")
        time.sleep(.75)
        print(user_motavation)
        time.sleep(.75)

    elif user_choice == "2":
        time.sleep(.75)

        meal = input("Enter meal here: ")
        user_add_meal.append(meal)
        time.sleep(.75)
        print("Logged!")
        time.sleep(.75)
        print(user_motavation)
        time.sleep(.75)

    elif user_choice == "3":
        time.sleep(.75)

        water = input("Enter how many fluid onces of water you drank here: ")
        user_add_water_intake.append(water)
        time.sleep(.75)
        print("Logged!")
        time.sleep(.75)
        print(user_motavation)
        time.sleep(.75)

    elif user_choice == "4":
        time.sleep(.75)

        accomplishment = input("Type your accomplishment here: ")
        user_add_accomplishment.append(accomplishment)
        time.sleep(.75)
    
        print("Logged!")
        time.sleep(.75)
        print(user_motavation)
        time.sleep(.75)

    elif user_choice == "5":
        time.sleep(.75)

        print("Here is your hard work!")
        time.sleep(.75)
        print("Workout(s) :",(user_add_workout))
        time.sleep(.75)
        print("Meal(s) :",(user_add_meal))
        time.sleep(.75)
        print("Water Intake(s) :",(user_add_water_intake))
        time.sleep(.75)
        print("Accomplishment(s) :",(user_add_accomplishment))
        time.sleep(2)


    elif user_choice == "6":
        time.sleep(.75)
        print("Have a nice day!")
        running = False



    else:
        print("Sorry please retype that. Please use numbers: 1, 2, 3, or 4.")
        pass