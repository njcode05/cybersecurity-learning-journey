# Day 01 – CIA Triad and Core Security Principles

## 1. CIA Triad

The CIA Triad is a fundamental model of information security. It consists of three principles:

### Confidentiality
Ensures that information is accessible only to authorized individuals.

**Examples:**
- Protecting student personal information.
- Using encryption to protect sensitive data.
- Implementing authentication and access control.

### Integrity
Ensures that information remains accurate, complete, and protected from unauthorized modification.

**Examples:**
- Preventing unauthorized changes to student marks.
- Using hashing and digital signatures to detect tampering.
- Maintaining audit logs.

### Availability
Ensures that systems and information are accessible to authorized users whenever needed.

**Examples:**
- Maintaining regular backups.
- Using redundant servers.
- Implementing DDoS protection and monitoring.

## 2. Core Security Principles

### Least Privilege
Users should receive only the permissions necessary to perform their tasks.

### Defense in Depth
Use multiple layers of security instead of depending on a single security mechanism.

### Fail-Safe Defaults
Access should be denied by default unless permission is explicitly granted.

### Separation of Duties
Critical tasks should be divided among multiple people to reduce misuse and fraud.

### Accountability
Activities should be traceable to the users who performed them through audit logs and monitoring.

## 3. Practical Lab – Role-Based Access Control (RBAC)

Created a Python program to simulate role-based access control.

**Roles implemented:**
- Student: View marks.
- Faculty: View and update marks.
- Admin: View marks, update marks, and manage users.
- Guest: No permissions.

**Concepts practised:**
- Role-Based Access Control.
- Authorization.
- Least Privilege.
- Fail-Safe Defaults.

## 4. CIA Triad – Security Incident Analysis

Analysed four security incidents involving an online college portal.

| Incident | CIA Principle |
|---|---|
| Unauthorized access to another student's records | Confidentiality |
| Unauthorized modification of students' marks | Integrity |
| College portal becoming unavailable | Availability |
| Unauthorized deletion of student records | Integrity and Availability; Confidentiality may also be affected if private data was accessed |

## 5. Key Learnings

- Authentication verifies who a user is; authorization determines what they can access.
- RBAC assigns permissions according to user roles.
- Digital signatures and MACs can help detect unauthorized modifications.
- Backups help recover deleted or lost information.
- Security requires multiple layers of protection.

## 6. Conclusion

The CIA Triad provides a foundation for identifying security risks in applications. Core security principles help design systems that protect sensitive information, prevent unauthorized actions, and maintain availability.