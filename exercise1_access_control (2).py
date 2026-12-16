
"""
Lab 3 - Exercise 01
Access Control Models

This program implements:
1. DAC - Discretionary Access Control
2. RBAC - Role-Based Access Control
3. MAC - Mandatory Access Control
4. ABAC - Attribute-Based Access Control
"""

from datetime import time


# =====================================================
# PART A: DISCRETIONARY ACCESS CONTROL (DAC)
# =====================================================

print("\n========== PART A: DAC ==========")

# Create users
users = ["Alice", "Bob", "Charlie"]

# Assign Alice as the owner of grades.txt
resource_owner = {
    "grades.txt": "Alice"
}

# Store user permissions
dac_permissions = {
    "grades.txt": {}
}


def grant_access(owner, resource, user, permission):
    """Allow the owner to grant read or write permission."""

    if resource not in resource_owner:
        print("Resource does not exist.")
        return False

    if resource_owner[resource] != owner:
        print("Access denied: Only the owner can grant permissions.")
        return False

    if user not in users:
        print("Unknown user.")
        return False

    if permission not in ["read", "write"]:
        print("Invalid permission.")
        return False

    dac_permissions[resource].setdefault(user, set())
    dac_permissions[resource][user].add(permission)

    print(f"{owner} granted {permission} permission to {user}.")
    return True


def check_dac_access(user, resource, permission):
    """Check whether access is granted or denied."""

    if resource not in resource_owner or user not in users:
        return False

    # The owner has full access
    if resource_owner[resource] == user:
        return True

    permissions = dac_permissions[resource].get(user, set())

    return permission in permissions


# Test DAC before and after granting permission

print("Before granting permission:")
print("Bob can read grades:",
      check_dac_access("Bob", "grades.txt", "read"))

grant_access("Alice", "grades.txt", "Bob", "read")

print("\nAfter granting permission:")
print("Bob can read grades:",
      check_dac_access("Bob", "grades.txt", "read"))

print("Bob can write grades:",
      check_dac_access("Bob", "grades.txt", "write"))


# =====================================================
# PART B: ROLE-BASED ACCESS CONTROL (RBAC)
# =====================================================

print("\n========== PART B: RBAC ==========")

# Define roles and permissions
roles = {
    "Student": {
        "view_courses",
        "submit_assignment"
    },

    "Teacher": {
        "view_courses",
        "view_grades",
        "edit_grades",
        "view_exam_document"
    },

    "Administrator": {
        "view_courses",
        "view_grades",
        "edit_grades",
        "manage_users",
        "view_exam_document"
    }
}

# Assign roles to users
user_roles = {
    "Alice": "Student",
    "Bob": "Teacher",
    "Charlie": "Administrator"
}


def check_rbac_access(user, permission):
    """Check whether a user's role has the requested permission."""

    if user not in user_roles:
        return False

    role = user_roles[user]

    if role not in roles:
        return False

    return permission in roles[role]


# Test RBAC

print("Can Student Alice edit grades?",
      check_rbac_access("Alice", "edit_grades"))

print("Can Teacher Bob view grades?",
      check_rbac_access("Bob", "view_grades"))

print("Can Administrator Charlie manage users?",
      check_rbac_access("Charlie", "manage_users"))


# =====================================================
# PART C: MANDATORY ACCESS CONTROL (MAC)
# =====================================================

print("\n========== PART C: MAC ==========")

# Define security levels
security_levels = {
    "Public": 0,
    "Confidential": 1,
    "Restricted": 2
}

# Assign clearance levels to users
user_clearance = {
    "Alice": "Confidential",
    "Bob": "Public",
    "Charlie": "Restricted"
}

# Assign security labels to resources
resource_labels = {
    "courses.txt": "Public",
    "grades.txt": "Confidential",
    "exam_secrets.txt": "Restricted"
}


def check_mac_access(user, resource):
    """Check whether user clearance is sufficient."""

    if user not in user_clearance:
        return False

    if resource not in resource_labels:
        return False

    user_level = security_levels[user_clearance[user]]
    resource_level = security_levels[resource_labels[resource]]

    return user_level >= resource_level


# Test MAC

print("Can Alice access grades.txt?",
      check_mac_access("Alice", "grades.txt"))

print("Can Bob access exam_secrets.txt?",
      check_mac_access("Bob", "exam_secrets.txt"))

print("Can Charlie access exam_secrets.txt?",
      check_mac_access("Charlie", "exam_secrets.txt"))


# =====================================================
# PART D: ATTRIBUTE-BASED ACCESS CONTROL (ABAC)
# =====================================================

print("\n========== PART D: ABAC ==========")

# Define permitted time window
PERMITTED_START = time(8, 0)
PERMITTED_END = time(18, 0)


def check_abac_access(user_attributes, access_time):
    """
    Access is allowed only if:
    1. User is a Teacher.
    2. Department is Computer Science.
    3. Access is during permitted hours.
    """

    correct_department = (
        user_attributes.get("department") == "Computer Science"
    )

    correct_role = (
        user_attributes.get("role") == "Teacher"
    )

    correct_time = (
        PERMITTED_START <= access_time < PERMITTED_END
    )

    return correct_department and correct_role and correct_time


# Define test cases
test_cases = [
    {
        "name": "Test 1: CS Teacher during permitted hours",
        "attributes": {
            "department": "Computer Science",
            "role": "Teacher"
        },
        "time": time(10, 0)
    },

    {
        "name": "Test 2: Teacher from another department",
        "attributes": {
            "department": "Mathematics",
            "role": "Teacher"
        },
        "time": time(10, 0)
    },

    {
        "name": "Test 3: CS Teacher outside permitted hours",
        "attributes": {
            "department": "Computer Science",
            "role": "Teacher"
        },
        "time": time(20, 0)
    }
]


# Compare RBAC and ABAC decisions

print("\nComparing RBAC and ABAC:")

for case in test_cases:

    rbac_result = check_rbac_access(
        "Bob", "view_exam_document"
    )

    abac_result = check_abac_access(
        case["attributes"], case["time"]
    )

    print("\n" + case["name"])

    print("RBAC decision:",
          "GRANTED" if rbac_result else "DENIED")

    print("ABAC decision:",
          "GRANTED" if abac_result else "DENIED")


# =====================================================
# END OF EXERCISE 01
# =====================================================

print("\n========== END OF EXERCISE 01 ==========")
