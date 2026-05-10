import hashlib
import os

# ==========================================
# USER AUTHENTICATION SYSTEM
# ==========================================

def hash_password(password):
    """Securely hash a password using SHA-256."""
    return hashlib.sha256(password.encode()).hexdigest()

def register():
    """Register a new user with a unique username."""
    print("\n--- User Registration ---")
    username = input("Enter a new username: ").strip()
    password = input("Enter a new password: ").strip()
    
    # Check if user already exists
    if os.path.exists('users.txt'):
        with open('users.txt', 'r') as file:
            for line in file:
                stored_user, _ = line.strip().split(',')
                if stored_user == username:
                    print("Error: Username already exists!")
                    return

    hashed_pw = hash_password(password)
    with open('users.txt', 'a') as file:
        file.write(f"{username},{hashed_pw}\n")
    print("Registration successful! You can now log in.")

def login():
    """Authenticate existing users."""
    print("\n--- User Login ---")
    username = input("Username: ").strip()
    password = input("Password: ").strip()
    
    if not os.path.exists('users.txt'):
        print("No users found. Please register first.")
        return False, None

    hashed_pw = hash_password(password)
    with open('users.txt', 'r') as file:
        for line in file:
            stored_user, stored_pw = line.strip().split(',')
            if stored_user == username and stored_pw == hashed_pw:
                print(f"Welcome back, {username}!")
                return True, username
                
    print("Invalid username or password.")
    return False, None

# ==========================================
# TASK MANAGEMENT SYSTEM
# ==========================================

def add_task(username):
    """Add a task to the user's specific file."""
    description = input("Enter task description: ")
    filename = f"tasks_{username}.txt"
    
    # Generate unique ID based on file length
    task_id = 1
    if os.path.exists(filename):
        with open(filename, 'r') as file:
            task_id = sum(1 for _ in file) + 1

    with open(filename, 'a') as file:
        file.write(f"{task_id},{description},Pending\n")
    print(f"Task added successfully! (ID: {task_id})")

def view_tasks(username):
    """Display all tasks for the logged-in user."""
    filename = f"tasks_{username}.txt"
    print("\n--- Your Tasks ---")
    
    if not os.path.exists(filename) or os.stat(filename).st_size == 0:
        print("Your task list is currently empty.")
        return

    with open(filename, 'r') as file:
        print(f"{'ID':<5} {'Description':<30} {'Status':<10}")
        print("-" * 45)
        for line in file:
            tid, desc, status = line.strip().split(',')
            print(f"{tid:<5} {desc:<30} {status:<10}")

def update_task_status(username):
    """Mark a specific task as 'Completed'."""
    view_tasks(username)
    task_id = input("\nEnter the ID of the task to mark as completed: ")
    filename = f"tasks_{username}.txt"
    updated_tasks = []
    found = False

    if os.path.exists(filename):
        with open(filename, 'r') as file:
            for line in file:
                tid, desc, status = line.strip().split(',')
                if tid == task_id:
                    status = "Completed"
                    found = True
                updated_tasks.append(f"{tid},{desc},{status}\n")
        
        with open(filename, 'w') as file:
            file.writelines(updated_tasks)
        
        if found: print(f"Task {task_id} updated to Completed.")
        else: print("Task ID not found.")

def delete_task(username):
    """Delete a task by its ID."""
    view_tasks(username)
    task_id = input("\nEnter the ID of the task to delete: ")
    filename = f"tasks_{username}.txt"
    updated_tasks = []
    found = False

    if os.path.exists(filename):
        with open(filename, 'r') as file:
            for line in file:
                tid, desc, status = line.strip().split(',')
                if tid != task_id:
                    updated_tasks.append(f"{tid},{desc},{status}\n")
                else:
                    found = True
        
        with open(filename, 'w') as file:
            file.writelines(updated_tasks)
            
        if found: print(f"Task {task_id} deleted successfully.")
        else: print("Task ID not found.")

# ==========================================
# MAIN INTERACTIVE INTERFACE
# ==========================================

def task_manager_menu(username):
    """Internal menu for logged-in users."""
    while True:
        print(f"\n--- {username}'s Task Manager ---")
        print("1. Add a Task")
        print("2. View Tasks")
        print("3. Mark Task as Completed")
        print("4. Delete a Task")
        print("5. Logout")
        
        choice = input("Select an option: ")
        if choice == '1': add_task(username)
        elif choice == '2': view_tasks(username)
        elif choice == '3': update_task_status(username)
        elif choice == '4': delete_task(username)
        elif choice == '5': 
            print("Logging out...")
            break
        else: print("Invalid choice.")

def main():
    """Primary Entry Point."""
    while True:
        print("\n=== TASK MANAGER SYSTEM ===")
        print("1. Register")
        print("2. Login")
        print("3. Exit")
        
        choice = input("Select an option: ")
        if choice == '1':
            register()
        elif choice == '2':
            success, user = login()
            if success:
                task_manager_menu(user)
        elif choice == '3':
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
