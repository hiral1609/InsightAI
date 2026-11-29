from tests.conftest import register_and_login


def test_health(client):
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json()["status"] == "healthy"


def test_register_login_me_and_isolation(client):
    headers1 = register_and_login(client, "user1@example.com", "Password123")
    me_resp = client.get("/api/auth/me", headers=headers1)
    assert me_resp.status_code == 200
    assert me_resp.json()["email"] == "user1@example.com"

    # Unauthenticated access rejected
    assert client.get("/api/datasets").status_code == 401

    # Duplicate email rejected
    dup = client.post(
        "/api/auth/register",
        json={"name": "Dup", "email": "user1@example.com", "password": "Password123"},
    )
    assert dup.status_code == 400
