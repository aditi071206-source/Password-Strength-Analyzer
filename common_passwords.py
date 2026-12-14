
COMMON_PASSWORDS = {
    "password",
    "password123",
    "12345678",
    "123456789",
    "1234567890",
    "qwerty",
    "qwerty123",
    "admin",
    "admin123",
    "welcome",
    "welcome123",
    "iloveyou",
    "abc123",
    "letmein",
    "monkey",
    "dragon",
    "football",
    "login",
    "master",
    "sunshine"
}

def is_common_password(password):
    """
    Check whether a password exists
    in the common password collection.
    """

    return password.lower() in COMMON_PASSWORDS