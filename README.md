🔐 UNIX Socket Access Gate

A Linux-Based Secure Inter-Process Communication and Role-Based Access Control System

📌 Project Overview

UNIX Socket Access Gate is a Linux-based security application developed using Python 3 and UNIX Domain Sockets. It provides secure communication between local processes while ensuring that only authorized users can perform specific operations.

The system uses the Linux "SO_PEERCRED" socket option to retrieve the connecting process credentials, including Process ID (PID), User ID (UID), and Group ID (GID).

Based on the retrieved UID, the application identifies the user's role and applies Role-Based Access Control (RBAC) to grant or deny access to requested operations.

It also maintains security logs and provides a Flask-based web dashboard to monitor access activities.

🎯 Objectives

- Establish secure local communication using UNIX Domain Sockets.
- Authenticate connecting processes using Linux peer credentials.
- Retrieve PID, UID, and GID directly from the operating system.
- Implement Role-Based Access Control (RBAC).
- Allow or deny operations based on user permissions.
- Maintain logs of authorized and unauthorized access attempts.
- Provide a web dashboard for security monitoring.

✨ Key Features

- UNIX Domain Socket Communication: Enables efficient communication between local processes.
- Process Authentication: Uses "SO_PEERCRED" to retrieve process credentials.
- Role-Based Access Control: Supports Admin, User, and Guest roles.
- Permission Management: Controls Read, Write, Delete, and View Security Logs operations.
- Security Logging: Records granted and denied access attempts.
- Multithreading: Handles multiple client connections using separate threads.
- Web Dashboard: Displays recent security activities and access statistics.
- JSON Communication: Exchanges structured requests and responses between client and server.

🛠️ Technologies Used

Technology| Purpose
Python 3| Core application development
Ubuntu Linux| Execution environment
UNIX Domain Sockets| Local inter-process communication
SO_PEERCRED| Process credential retrieval
Flask| Web dashboard
HTML, CSS, JavaScript| Dashboard interface
Python Logging| Security activity monitoring
Visual Studio Code| Development environment

🏗️ System Architecture

The application follows a client-server architecture.

Execution Flow:

1. Client sends a request through the UNIX Domain Socket.
2. Server accepts the client connection.
3. Server retrieves PID, UID, and GID using "SO_PEERCRED".
4. UID is mapped to the corresponding user role.
5. Requested operation is checked against role permissions.
6. Access is granted or denied.
7. The event is recorded in the security log.
8. Server sends a JSON response to the client.
9. Flask dashboard displays the recorded security activities.

👥 Role-Based Permissions

Role| Read| Write| Delete| View Logs
Admin| ✅| ✅| ✅| ✅
User| ✅| ✅| ❌| ❌
Guest| ✅| ❌| ❌| ❌

📂 Project Structure

UNIX-Socket-Access-Gate/
│
├── server.py
├── client.py
├── config.py
├── dashboard.py
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
├── logs/
│   └── access.log
│
├── README.md
└── requirements.txt

⚙️ Installation and Setup

1. Clone the Repository

git clone <your-github-repository-link>

2. Navigate to the Project Directory

cd UNIX-Socket-Access-Gate

3. Install Dependencies

pip install flask

4. Start the Server

python3 server.py

5. Run the Client

Open another terminal and execute:

python3 client.py

6. Access the Security Dashboard

Run the dashboard:

python3 dashboard.py

Open your browser and visit:

http://127.0.0.1:5000

Note: Run the application in a Linux environment that supports "SO_PEERCRED". Ensure the Flask templates and static files are present before starting the dashboard.

🧪 Available Operations

Operation| Description
Read| Requests read access
Write| Requests write access
Delete| Requests delete access
View Security Logs| Retrieves recent security log records
Exit| Terminates the client application

📊 Expected Results

- Successful local client-server communication.
- Automatic retrieval of process credentials.
- Permission-based access decisions.
- Rejection of unauthorized operations.
- Recording of granted and denied access attempts.
- Dashboard displaying security events and access statistics.

🔮 Future Enhancements

- Implement actual protected file operations.
- Add configurable UID-to-role administration.
- Introduce dashboard authentication.
- Add advanced security log filtering and exporting.
- Implement log rotation.
- Improve socket lifecycle management.
- Extend testing with multiple local users.

🎓 Academic Information

Project Title: UNIX Socket Access Gate

Course: UNIX/Linux System Programming

Department: Computer Science and Engineering

Institution: RV Institute of Technology and Management

Submitted By: Nikhita M Sherakhane

USN: 1RF24CS113

📚 References

- "Python Documentation" (https://docs.python.org/3/)
- "Python Socket Documentation" (https://docs.python.org/3/library/socket.html)
- "Flask Documentation" (https://flask.palletsprojects.com/)
- "Linux UNIX Socket Documentation" (https://man7.org/linux/man-pages/man7/unix.7.html)

---

⭐ If you find this project useful, consider giving this repository a star!
