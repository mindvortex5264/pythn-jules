# Deployment Guide (Non-Docker)

This guide provides step-by-step instructions for setting up and deploying the Gold Shop application on a standard Linux server (like Ubuntu 22.04) without using Docker.

## 1. Prerequisites

Before you begin, you will need `sudo` privileges and the following software installed on your server.

### 1.1 Installing Git
```bash
sudo apt update
sudo apt install git -y
```

### 1.2 Installing Python & Pip
The application requires Python 3.11 or higher.
```bash
sudo apt install python3.11 python3.11-venv python3-pip -y
```

### 1.3 Installing Node.js & npm
Node.js is required for the frontend. We recommend using NodeSource to get a recent version.
```bash
curl -fsSL https://deb.nodesource.com/setup_20.x | sudo -E bash -
sudo apt-get install -y nodejs
```

### 1.4 Installing PostgreSQL
```bash
sudo apt install postgresql postgresql-contrib -y
```

## 2. Backend Setup

### Step 2.1: Clone the Repository
Clone this repository to your server, for example in your home directory.
```bash
git clone <repository_url>
cd <repository_directory>
```

### Step 2.2: Set up PostgreSQL
You need to create a database and a user for the application.
```bash
# Log in as the postgres superuser
sudo -u postgres psql

# In the psql prompt, run the following commands.
# Replace 'your_strong_password_here' with a secure password.
CREATE DATABASE goldshop;
CREATE USER goldshop_user WITH PASSWORD 'your_strong_password_here';
GRANT ALL PRIVILEGES ON DATABASE goldshop TO goldshop_user;
GRANT ALL ON SCHEMA public TO goldshop_user;
\q
```

### Step 2.3: Configure Environment Variables
Copy the example environment file and fill in your database credentials.
```bash
cp backend/.env.example backend/.env
```
Now, edit `backend/.env` with a text editor (like `nano` or `vim`).
- Set the `DATABASE_URL` to `postgresql://goldshop_user:your_strong_password_here@localhost/goldshop`.
- Change the `SECRET_KEY` to a long, random, and unique string.

## 3. Frontend Setup

The frontend must be "built" into static files before it can be served.
```bash
cd frontend
npm install
npm run build
cd ..
```
This creates a `dist` directory inside `frontend` containing the static HTML, CSS, and JavaScript files.

## 4. Running the Application

### Step 4.1: Run the Backend Server
The provided production start script handles the Python environment setup, database migrations, and starts the application server using Gunicorn.
```bash
bash scripts/start_prod.sh
```
The backend will now be running on `http://localhost:8000`. For long-term use, it's highly recommended to run this script as a `systemd` service to ensure it runs automatically and is restarted on failure.

### Step 4.2: Serve the Frontend with a Web Server
The compiled frontend assets in `frontend/dist` must be served by a web server like **Nginx**. Nginx will also act as a reverse proxy, forwarding API requests to our backend server.

**Install Nginx:**
```bash
sudo apt install nginx -y
```

**Configure Nginx:**
Create a new Nginx configuration file:
```bash
sudo nano /etc/nginx/sites-available/goldshop
```
Paste the following configuration into the file. **Remember to replace `your_domain.com` with your server's domain or IP address, and `/path/to/your/project` with the actual path to the project directory.**

```nginx
server {
    listen 80;
    server_name your_domain.com;

    # Serve frontend files
    location / {
        root /path/to/your/project/frontend/dist;
        try_files $uri /index.html;
    }

    # Proxy API requests to the backend
    location /api/ {
        proxy_pass http://localhost:8000/;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```
Save and close the file. Then, enable the site and restart Nginx:
```bash
sudo ln -s /etc/nginx/sites-available/goldshop /etc/nginx/sites-enabled/
sudo nginx -t # Test the configuration
sudo systemctl restart nginx
```

## 5. First-Time Setup: Creating Your Admin User

Your application is now live!

1.  Open your web browser and navigate to `http://your_domain.com`.
2.  You will be redirected to the login page. Click the "**Sign up**" link at the bottom.
3.  This will take you to the `/register` page.
4.  Fill out the form to create your first user account. This will be your primary admin account.
5.  After registering, you will be redirected back to the login page. Sign in with your new credentials to begin using the application.
