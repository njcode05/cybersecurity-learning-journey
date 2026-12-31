# Lab 01: Role-Based Access Control (RBAC)

## Objective
Understand how applications restrict access
based on user roles and permissions.

## Technologies
- Python

## Roles
- Student
- Faculty
- Admin

## Concepts Practised
- Role-Based Access Control
- Authorization
- Least Privilege
- Fail-Safe Defaults

## Practical Implementation
Created a Python function called check_access()
to verify whether a user has permission to
perform a particular action.

## Testing
- Student accessing marks: Granted
- Student updating marks: Denied
- Faculty updating marks: Granted
- Admin managing users: Granted
- Guest accessing marks: Denied

## Key Learning
Access should only be granted when a user
has explicitly assigned permissions.

## Disclaimer
This is a beginner educational simulation,
not a production-ready access control system.