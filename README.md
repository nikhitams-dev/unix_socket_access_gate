# UNIX Socket Access Gate

## Project Overview

UNIX Socket Access Gate is a Linux-based security application
that controls communication between local processes using
UNIX Domain Sockets and operating-system peer credentials.

It verifies the identity of connecting processes and applies
role-based access control to protect restricted operations.

## Objectives

- Establish secure local communication.
- Authenticate clients using peer credentials.
- Identify process ID, user ID and group ID.
- Implement role-based access control.
- Prevent unauthorized operations.
- Maintain access activity logs.
- Provide a web-based security dashboard.

## Technologies Used

- Python 3
- Flask
- UNIX Domain Sockets
- Linux SO_PEERCRED
- HTML5
- CSS3
- JavaScript
- Ubuntu Linux
- Visual Studio Code

## Project Structure

UnixSocketAccessGate/
│
├── server.py
├── client.py
├── config.py
├── dashboard.py
├── README.md
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
└── logs/
    └── access.log

## Main Modules

### 1. Server Module
Creates a UNIX domain socket and handles client connections.

### 2. Client Module
Sends access requests and receives authorization responses.

### 3. Authentication Module
Uses Linux peer credentials to identify connecting processes.

### 4. Authorization Module
Checks permissions based on assigned user roles.

### 5. Logging Module
Records authorized and rejected access attempts.

### 6. Dashboard Module
Displays security information and access activity.

## Expected Outcome

The application provides secure local process communication,
credential verification, permission checking and access
monitoring through a web dashboard.

## How to Run

Start the socket server:

python3 server.py

Start the client in another terminal:

python3 client.py

Start the dashboard in another terminal:

python3 dashboard.py

Open the dashboard in a browser:

http://127.0.0.1:5000

## Conclusion

UNIX Socket Access Gate demonstrates how Linux peer
credentials and role-based authorization can be used
to protect communication between local processes.