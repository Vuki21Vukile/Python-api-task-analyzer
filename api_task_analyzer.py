
import requests
import json

try:
    response = requests.get("https://jsonplaceholder.typicode.com/todos",timeout=10) #getting a request from a web-site
    response.raise_for_status() #this checks if the URL is valid, if its invalid it raises and HTTPError

except requests.exceptions.ConnectionError:  #error handeling for different types of errors, and a following message
    print("Connection Error")

except requests.exceptions.Timeout:
    print("Request Timed out")

except requests.exceptions.HTTPError as error:
    print(f"HTTP Error {error}")

except requests.exceptions.RequestException as error:
    print(f"Request Exception {error}")

else: #this else runs just if the try block succeeded without any errors
    data = response.json()  #im storing data as a json file

    total_completed_tasks = 0
    total_uncompleted_tasks = 0

    for task in data:        #count for uncompleted/completed tasks
        if task['completed']:
            total_completed_tasks += 1
        else:
            total_uncompleted_tasks += 1

    completion_rate = total_completed_tasks / len(data) * 100 #this is a % of how many tasks are completed

    results = {"Total tasks": len(data),                           #printing results
               "Total completed tasks": total_completed_tasks,
               "Total uncompleted tasks": total_uncompleted_tasks,
               "Completion rate": completion_rate}
    print(results)

    while True:
        print("\nTo show completed tasks press 1")  #mini console menu that lets a user to chose what option does he want
        print("To show uncompleted tasks press 2")
        print("To show a task of a specific user (userId) press 3")
        print("To exit press 4")
        user_input = input("Enter your choice: ")
        print()

        try:        #this try block is for checking if the user input is in the range of valid numbers
            user_input = int(user_input)
            if user_input not in (1,2,3,4):
                print("Invalid choice")
                continue

        except ValueError:  #if the user enters something that is not an int
            print("You need to enter int")
            continue

        for task in data:
            if user_input == 1: #if the user choice is 1 just print completed tasks
                if task['completed']:
                    print(task)

            elif user_input == 2:  #if the user choice is 2 just print uncompleted tasks
                if not task['completed']:
                    print(task)

        if user_input == 3: #if the user choice is 3 let them input a userid. Soo they can search a task by a specific userid
            try:        #this try block is for checking if the user input is in the range of valid numbers
                user_id_input = int(input("Enter your userId: "))
                if user_id_input not in (1, 2, 3, 4, 5, 6, 7, 8, 9, 10):
                    print("\nInvalid choice")
                    continue

            except ValueError: #if the user enters something that is not an int
                print("\nYou need to enter int")
                continue

            for task in data:   #if the user input is the same as a userid of a task print that task
                if task["userId"] == user_id_input:
                    print(task)

        elif user_input == 4:   #if the user input is 4 just exit the whole program
            break

    with open("report.json", "w", encoding="utf-8") as file:    #and at the end "dump" or send results to a json file
        json.dump(results, file, indent=4)