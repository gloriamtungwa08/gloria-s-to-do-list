
task =[]

name = input("Enter your name:")
print(f"Welcome, {name}!")

def add_task():
    global task
    task = input("Enter a task:")

    if task == "":
        task = task
    else:
         tasks =task + task

    return tasks
    
def view_tasks ():
    if task == "":
       return "Your to do list is empty."
    else:
       return task
    
while True:
    print("\nTo Do List")
    print("1.Add task")
    print("2.View tasks")
    print("3.Exit")

    try:
      choice = int(input("Enter your choice:"))

      if choice == 1:
        add_task()
        print("Task added successfully!")

      elif choice == 2:
         print(view_tasks())

      elif choice == 3:
        print("Goodbye!")
        break
     
      else:
       print("Invalid choice.")

    except ValueError:
       print("Please enter a number only.")
