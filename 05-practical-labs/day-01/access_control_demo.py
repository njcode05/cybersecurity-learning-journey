permissions = {
    "Student" : ["view_marks"],
    "Faculty" : ["view_marks", "update_marks"],
    "Admin" : ["view_marks", "update_marks", "manage_users"]
}

def check_access(role, action):
    if action in permissions.get(role, []):
        return "Access Granted"

    return "Access Denied"

print(check_access("Student", "view_marks"))
print(check_access("Student", "update_marks"))
print(check_access("Faculty", "update_marks"))
print(check_access("Admin", "manage_users"))

# unknown user role tries to access marks
print(check_access("Guest", "view_marks"))