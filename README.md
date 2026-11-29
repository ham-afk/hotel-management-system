# Hotel Management System

A desktop application that automates hotel operations: room bookings, billing and cancellations. 

## Features
- **Admin login and registration:** admins register by name and log in to access the system.
- **Room booking:** records customer name, room type (standard, deluxe or suite) and check-in/check-out dates, then calculates the stay length and room cost automatically.
- **Billing:** adds gym, swimming pool and spa usage (hours per day) to the room cost and generates an itemised final bill, saved to the database.
- **Cancellations:** cancel a booking by ID, and view all cancelled bookings in a separate tab.

## Tech stack
- Python 3
- Tkinter (GUI)
- MySQL
- mysql-connector-python

## How to run
1. Install Python 3 and MySQL Server.
2. Install the connector: `pip install mysql-connector-python`
3. Create the database and tables by running `database.sql` in MySQL.
4. Open `main.py` and replace `your_password` with your own MySQL password.
5. Run: `python main.py`

## What I learned
Building a GUI with Tkinter, designing a relational database, and connecting a Python front end to MySQL.

## Screenshots

![Admin login](screenshots/1-login.png)
![Room booking](screenshots/2-room-booking.png)
![Billing](screenshots/3-billing.png)
![Cancelled bookings](screenshots/4-cancelled-bookings.png)
