first_and_last_name = input("Enter your first name and last names: \n")

def greeting(user_name) : 
    # turn name in to lower case letters
    name = user_name.lower()

    # get the length of the name
    lenth_of_name = len(name)

    # find the index of the name space
    index = name.find(" ")

    # generate first name and last name with first letter capital
    first_name = name[0:index].capitalize()
    last_name = name[index+1:lenth_of_name].capitalize()

    # retrun the greetings
    greet = "Hi {first_name} {last_name}, you have wonderful day!"
    return greet.format(first_name=first_name, last_name=last_name)

user_greetings = greeting(first_and_last_name) # calling the greet function
print(user_greetings)

