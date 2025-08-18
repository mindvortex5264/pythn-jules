# Windows Development Setup Guide

This guide provides step-by-step instructions for setting up and running the Gold Shop application on a local Windows machine for development. These commands should be run in **PowerShell** or the **Windows Terminal**. The integrated terminal in VS Code is a great place to run these commands.

## 1. Prerequisites

Before you begin, you must install several pieces of software.

### 1.1 Installing Git
If you don't have Git installed, download and install it from [git-scm.com](https://git-scm.com/download/win).

### 1.2 Installing Python
Download and install Python 3.11 or higher from the [official Python website](https://www.python.org/downloads/windows/). **Important:** During installation, make sure to check the box that says "**Add Python to PATH**".

### 1.3 Installing Node.js & npm
Download and install the LTS version of Node.js from the [official Node.js website](https://nodejs.org/en). npm is included with the installation.

### 1.4 Installing PostgreSQL
Download and run the installer for PostgreSQL from the [official EDB website](https://www.enterprisedb.com/downloads/postgres-postgresql-downloads).
- During installation, you will be asked to set a password for the `postgres` superuser. **Remember this password.**
- After installation, the "Application Stack Builder" may launch. You can close this.

## 2. Project Setup

### Step 2.1: Clone the Repository
Open PowerShell or your terminal and clone the repository:
```powershell
git clone <repository_url>
cd <repository_directory>
```

### Step 2.2: Set up PostgreSQL Database
You need to create a dedicated database and user for the application.
1.  Open the `psql` shell that was installed with PostgreSQL. You can usually find it in the Start Menu.
2.  It will ask for the server, database, port, and username. Press Enter for the defaults.
3.  Enter the password for the `postgres` user that you set during installation.
4.  In the `psql` prompt, run the following commands. Replace `'your_strong_password_here'` with a password for the new application user.
```sql
CREATE DATABASE goldshop;
CREATE USER goldshop_user WITH PASSWORD 'your_strong_password_here';
GRANT ALL PRIVILEGES ON DATABASE goldshop TO goldshop_user;
GRANT ALL ON SCHEMA public TO goldshop_user;
\q
```

### Step 2.3: Configure Backend Environment
1.  **Create a virtual environment:**
    ```powershell
    cd backend
    python -m venv .venv
    ```
2.  **Activate the virtual environment:**
    ```powershell
    .\.venv\Scripts\Activate.ps1
    ```
    _If you get an error about running scripts being disabled, you may need to run `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process` and try again._

3.  **Install dependencies:**
    ```powershell
    pip install -r requirements.txt
    ```
4.  **Configure `.env` file:**
    ```powershell
    copy .env.example .env
    ```
    Open the new `backend\.env` file in a text editor.
    - Set `DATABASE_URL` to `postgresql://goldshop_user:your_strong_password_here@localhost/goldshop`.
    - Change `SECRET_KEY` to a long, random string.

5.  **Run Database Migrations:**
    With the virtual environment still active, run Alembic to create the database tables.
    ```powershell
    alembic upgrade head
    ```

## 3. Running the Application for Development

For development, you will need to run the backend and frontend servers in two separate terminals.

### Terminal 1: Run the Backend
1.  Open a new terminal.
2.  Navigate to the `backend` directory.
3.  Activate the virtual environment: `.\.venv\Scripts\Activate.ps1`
4.  Start the Uvicorn server:
    ```powershell
    uvicorn main:app --reload
    ```
The backend API is now running on `http://localhost:8000`.

### Terminal 2: Run the Frontend
1.  Open a second, separate terminal.
2.  Navigate to the `frontend` directory.
3.  Install dependencies: `npm install`
4.  Start the Vite development server:
    ```powershell
    npm run dev
    ```
The frontend is now running on `http://localhost:5173`.

## 4. First-Time Setup

1.  Open your web browser and navigate to `http://localhost:5173`.
2.  You will see the login page. Click the "**Sign up**" link at the bottom to go to the registration page.
3.  Fill out the form to create your first user account.
4.  You will be redirected to the login page. Sign in with your new credentials to begin using the application.
