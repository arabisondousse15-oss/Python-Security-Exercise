
"""
Lab 3 - Exercise 03
Identity and Access Management (IAM)

This program manages:
1. User accounts
2. User roles and permissions
3. User information
4. Account deactivation
5. Audit log
"""

from datetime import datetime


# =====================================================
# PART 1: DEFINE ROLES AND PERMISSIONS
# =====================================================

roles = {
    "Student": {
        "view_courses",
        "submit_assignment"
    },

    "Teacher": {
        "view_courses",
        "view_grades",
        "edit_grades"
    },

    "Administrator": {
        "view_courses",
        "view_grades",
        "edit_grades",
        "manage_users"
    }
}


# =====================================================
# PART 2: CREATE USERS
# =====================================================

users = {

    "S001": {
        "name": "Alice",
        "role": "Student",
        "department": "Medicine",
        "active": True
    },

    "S002": {
        "name": "David",
        "role": "Student",
        "department": "Computer Science",
        "active": True
    },

    "T001": {
        "name": "Bob",
        "role": "Teacher",
        "department": "Computer Science",
        "active": True
    },

    "A001": {
        "name": "Charlie",
        "role": "Administrator",
        "department": "Administration",
        "active": True
    }
}


# =====================================================
# PART 3: AUDIT LOG
# =====================================================

audit_log = []


def log_operation(operation):
    """Record an operation with its date and time."""

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    audit_log.append({
        "timestamp": timestamp,
        "operation": operation
    })


# Record initial user creation
for user_id, user_data in users.items():
    log_operation(
        f"Created account: {user_data['name']} ({user_id})"
    )


# =====================================================
# PART 4: CREATE A USER
# =====================================================

def create_user():
    """Register a new user with a unique ID and role."""

    print("\n--- Create a New User ---")

    user_id = input("Enter user ID: ").strip()

    if not user_id:
        print("Error: User ID cannot be empty.")
        return

    if user_id in users:
        print("Error: This user ID already exists.")
        return

    name = input("Enter user name: ").strip()

    if not name:
        print("Error: Name cannot be empty.")
        return

    print("Available roles:", ", ".join(roles.keys()))

    role = input("Enter user role: ").strip().title()

    if role not in roles:
        print("Error: Invalid role.")
        return

    department = input("Enter department: ").strip()

    if not department:
        print("Error: Department cannot be empty.")
        return

    users[user_id] = {
        "name": name,
        "role": role,
        "department": department,
        "active": True
    }

    log_operation(f"Created account: {name} ({user_id})")

    print("User created successfully!")


# =====================================================
# PART 5: ASSIGN OR CHANGE A ROLE
# =====================================================

def change_role():
    """Assign a new role to an existing user."""

    print("\n--- Change User Role ---")

    user_id = input("Enter user ID: ").strip()

    if user_id not in users:
        print("Error: User not found.")
        return

    if not users[user_id]["active"]:
        print("Error: Cannot change the role of a deactivated user.")
        return

    print("Available roles:", ", ".join(roles.keys()))

    new_role = input("Enter new role: ").strip().title()

    if new_role not in roles:
        print("Error: Invalid role.")
        return

    old_role = users[user_id]["role"]

    users[user_id]["role"] = new_role

    log_operation(
        f"Changed role of {user_id} from {old_role} to {new_role}"
    )

    print("Role updated successfully!")


# =====================================================
# PART 6: DISPLAY USER PERMISSIONS
# =====================================================

def display_permissions():
    """Display permissions associated with a user's role."""

    print("\n--- Display User Permissions ---")

    user_id = input("Enter user ID: ").strip()

    if user_id not in users:
        print("Error: User not found.")
        return

    user = users[user_id]

    print("Name:", user["name"])
    print("Role:", user["role"])
    print("Status:", "Active" if user["active"] else "Deactivated")

    # Deactivated users cannot receive access
    if not user["active"]:
        print("Access denied: Account is deactivated.")
        print("No permissions are available.")
        return

    print("Permissions:")

    for permission in sorted(roles[user["role"]]):
        print("-", permission)


# =====================================================
# PART 7: UPDATE USER INFORMATION
# =====================================================

def update_user():
    """Update non-sensitive user information."""

    print("\n--- Update User Information ---")

    user_id = input("Enter user ID: ").strip()

    if user_id not in users:
        print("Error: User not found.")
        return

    if not users[user_id]["active"]:
        print("Error: Cannot update a deactivated user.")
        return

    print("Current department:",
          users[user_id]["department"])

    new_department = input("Enter new department: ").strip()

    if not new_department:
        print("Error: Department cannot be empty.")
        return

    old_department = users[user_id]["department"]

    users[user_id]["department"] = new_department

    log_operation(
        f"Updated department of {user_id}: "
        f"{old_department} -> {new_department}"
    )

    print("User information updated successfully!")


# =====================================================
# PART 8: DEACTIVATE AN ACCOUNT
# =====================================================

def deactivate_account():
    """Disable a user's account."""

    print("\n--- Deactivate Account ---")

    user_id = input("Enter user ID: ").strip()

    if user_id not in users:
        print("Error: User not found.")
        return

    if not users[user_id]["active"]:
        print("Account is already deactivated.")
        return

    users[user_id]["active"] = False

    log_operation(f"Deactivated account: {user_id}")

    print("Account deactivated successfully!")
    print("The user can no longer access the platform.")


# =====================================================
# PART 9: CHECK USER ACCESS
# =====================================================

def check_user_access(user_id, permission):
    """Check access while considering account status."""

    if user_id not in users:
        return False

    user = users[user_id]

    if not user["active"]:
        return False

    user_role = user["role"]

    return permission in roles[user_role]


# =====================================================
# PART 10: DISPLAY AUDIT LOG
# =====================================================

def display_audit_log():
    """Display all recorded operations."""

    print("\n--- AUDIT LOG ---")

    if not audit_log:
        print("No operations recorded.")
        return

    for entry in audit_log:
        print(
            f"[{entry['timestamp']}] "
            f"{entry['operation']}"
        )


# =====================================================
# PART 11: DISPLAY ALL USERS
# =====================================================

def display_all_users():
    """Display all registered users."""

    print("\n--- REGISTERED USERS ---")

    for user_id, user in users.items():

        status = "Active" if user["active"] else "Deactivated"

        print(
            f"ID: {user_id} | "
            f"Name: {user['name']} | "
            f"Role: {user['role']} | "
            f"Department: {user['department']} | "
            f"Status: {status}"
        )


# =====================================================
# PART 12: MAIN MENU
# =====================================================

def main():

    while True:

        print("\n===================================")
        print(" IDENTITY AND ACCESS MANAGEMENT")
        print("===================================")

        print("1. Create a user")
        print("2. Assign or change a role")
        print("3. Display user permissions")
        print("4. Update user information")
        print("5. Deactivate an account")
        print("6. Display audit log")
        print("7. Display all users")
        print("0. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            create_user()

        elif choice == "2":
            change_role()

        elif choice == "3":
            display_permissions()

        elif choice == "4":
            update_user()

        elif choice == "5":
            deactivate_account()

        elif choice == "6":
            display_audit_log()

        elif choice == "7":
            display_all_users()

        elif choice == "0":
            print("Exiting IAM application. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


# =====================================================
# START THE APPLICATION
# =====================================================

if __name__ == "__main__":
    main()
