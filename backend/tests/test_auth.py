def test_register_user_success(client):
    """Test successful user registration."""
    response = client.post(
        "/auth/register",
        json={"username": "testuser", "email": "test@example.com", "password": "password123"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["username"] == "testuser"
    assert data["email"] == "test@example.com"
    assert "id" in data

def test_register_user_duplicate_username(client):
    """Test registration with a duplicate username fails."""
    client.post(
        "/auth/register",
        json={"username": "dupuser", "email": "dup@example.com", "password": "password123"},
    )
    response = client.post(
        "/auth/register",
        json={"username": "dupuser", "email": "another@example.com", "password": "password123"},
    )
    assert response.status_code == 400
    assert response.json()["detail"] == "Username already registered"

def test_login_for_access_token(client):
    """Test successful login and token generation."""
    client.post(
        "/auth/register",
        json={"username": "loginuser", "email": "login@example.com", "password": "password123"},
    )
    response = client.post(
        "/auth/token",
        data={"username": "loginuser", "password": "password123"},
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"

def test_login_incorrect_password(client):
    """Test login with an incorrect password."""
    client.post(
        "/auth/register",
        json={"username": "wrongpassuser", "email": "wrongpass@example.com", "password": "password123"},
    )
    response = client.post(
        "/auth/token",
        data={"username": "wrongpassuser", "password": "wrongpassword"},
    )
    assert response.status_code == 401
    assert response.json()["detail"] == "Incorrect username or password"

def test_read_users_me_success(auth_client):
    """Test accessing a protected endpoint with a valid token."""
    response = auth_client.get("/users/me")
    assert response.status_code == 200
    data = response.json()
    assert data["username"] == "testuser"
    assert data["email"] == "test@example.com"

def test_read_users_me_no_token(client):
    """Test accessing a protected endpoint without a token."""
    response = client.get("/users/me")
    assert response.status_code == 401
    assert response.json()["detail"] == "Not authenticated"
