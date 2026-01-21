# CodeVocado

A Flask-based web application for managing educational tests, assignments, and demo bookings.

## Features

- **User Authentication**: Signup and login functionality
- **Demo Booking**: Allow users to book demo sessions
- **Test Management**: Create and manage tests
- **Assignment Management**: Assign tests to users and track assignments
- **Responsive UI**: HTML templates for various pages

## Technologies Used

- **Backend**: Flask (Python)
- **Database**: SQLite
- **Frontend**: HTML, CSS (via templates)

## Setup Instructions

1. **Clone the repository**:
   ```
   git clone <your-repo-url>
   cd task-1
   ```

2. **Install dependencies**:
   ```
   pip install flask
   ```

3. **Initialize the database**:
   ```
   python init_db.py
   ```
   This will create the necessary tables in `codevocado.db`.

4. **Run the application**:
   ```
   python app.py
   ```
   The app will run on `http://127.0.0.1:5000/` in debug mode.

## Database Schema

- **users**: Stores user information (id, username, password)
- **demo_bookings**: Stores demo booking requests (id, name, email, phone, message, created_at)
- **tests**: Stores test details (id, title, description, created_by, created_at)
- **assignments**: Links tests to users (id, test_id, user_id, assigned_at)

## Usage

- **Home**: Access the main page
- **Signup/Login**: Create an account or log in
- **Book Demo**: Submit a demo request
- **Create Test**: Add new tests (requires login)
- **Manage Assignments**: View and manage test assignments

## Contributing

Feel free to fork and contribute to this project.

## License

This project is open-source.