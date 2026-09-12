

import auth


def test_auth_functionality():
    """Test the authentication functionality"""
    assert auth.authenticate("admin", "password123") is True
    assert auth.authenticate("user", "wrongpassword") is False
def test_auth_invalid_user():
    """Test authentication with invalid user"""
    assert auth.authenticate("nobody", "password123") is False

#TODO Run with a framework  end to end 