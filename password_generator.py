
import secrets
import string


def generate_password(length=16):
    """Generate one secure random password."""

    if length < 4:
        raise ValueError("Password length must be at least 4.")

    uppercase = secrets.choice(string.ascii_uppercase)
    lowercase = secrets.choice(string.ascii_lowercase)
    number = secrets.choice(string.digits)
    special = secrets.choice("!@#$%^&*()-_=+?")

    all_characters = (
        string.ascii_letters
        + string.digits
        + "!@#$%^&*()-_=+?"
    )

    remaining = [
        secrets.choice(all_characters)
        for _ in range(length - 4)
    ]

    password_list = [
        uppercase,
        lowercase,
        number,
        special
    ] + remaining

    secrets.SystemRandom().shuffle(password_list)

    return "".join(password_list)


def generate_alternatives(count=3, length=16):
    """Generate multiple password alternatives."""

    return [
        generate_password(length)
        for _ in range(count)
    ]
