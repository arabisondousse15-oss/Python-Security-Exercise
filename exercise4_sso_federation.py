
"""
Lab 3 - Exercise 04
Single Sign-On (SSO) and Identity Federation

This program implements:
1. Understanding SSO
2. Local SSO Simulation
3. Identity Federation
"""

from datetime import datetime, timedelta
import secrets


# =====================================================
# PART A: UNDERSTANDING SSO
# =====================================================

print("\n========== PART A: UNDERSTANDING SSO ==========")

# Identify the main components

user = "Student01"

identity_provider = "University A IdP"

service_providers = [
    "Moodle",
    "Library Portal"
]

print("User:", user)
print("Identity Provider:", identity_provider)
print("Service Providers:", service_providers)

print("\nSSO Process:")
print("1. User authenticates with the Identity Provider.")
print("2. IdP creates an authentication session.")
print("3. Moodle verifies the session.")
print("4. Library Portal verifies the same session.")
print("5. User accesses both services without logging in again.")


# =====================================================
# PART B: LOCAL SSO SIMULATION
# =====================================================

print("\n========== PART B: LOCAL SSO SIMULATION ==========")


# Fictitious user credentials
test_users = {
    "student01": "password123"
}

# Store active sessions
sessions = {}

# Session duration: 60 seconds
SESSION_DURATION = 60


# -----------------------------------------------------
# 1. IDENTITY PROVIDER (IdP)
# -----------------------------------------------------

def authenticate_user(username, password):
    """
    Verify user credentials.
    If correct, create a session token.
    """

    if username not in test_users:
        print("Authentication failed: Unknown user.")
        return None

    if test_users[username] != password:
        print("Authentication failed: Incorrect password.")
        return None

    # Generate a random session token
    token = secrets.token_urlsafe(32)

    # Store the session with expiration time
    sessions[token] = {
        "username": username,
        "expires_at": datetime.now() + timedelta(
            seconds=SESSION_DURATION
        )
    }

    print("Authentication successful!")
    print("SSO session created.")

    return token


# -----------------------------------------------------
# 2. SESSION VALIDATION
# -----------------------------------------------------

def validate_session(token):
    """Check whether a session token is valid and not expired."""

    if not token:
        return False

    if token not in sessions:
        return False

    session = sessions[token]

    if datetime.now() >= session["expires_at"]:
        return False

    return True


# -----------------------------------------------------
# 3. SERVICE PROVIDERS
# -----------------------------------------------------

def access_service(service_name, token):
    """
    A Service Provider checks the session
    before granting access.
    """

    print("\nAccessing:", service_name)

    if validate_session(token):
        username = sessions[token]["username"]

        print("Access GRANTED.")
        print("Welcome,", username)

        return True

    print("Access DENIED: Invalid, missing or expired token.")

    return False


# -----------------------------------------------------
# 4. TEST SUCCESSFUL SSO
# -----------------------------------------------------

print("\n--- Test 1: Successful SSO Authentication ---")

token = authenticate_user(
    "student01",
    "password123"
)

# Access Moodle
access_service("Moodle", token)

# Access Library Portal using the same token
access_service("Library Portal", token)


# -----------------------------------------------------
# 5. TEST INVALID AND MISSING TOKENS
# -----------------------------------------------------

print("\n--- Test 2: Missing Token ---")

access_service("Moodle", None)


print("\n--- Test 3: Invalid Token ---")

access_service("Library Portal", "invalid_token")


# -----------------------------------------------------
# 6. TEST EXPIRED TOKEN
# -----------------------------------------------------

print("\n--- Test 4: Expired Token ---")

expired_token = secrets.token_urlsafe(32)

sessions[expired_token] = {
    "username": "student01",
    "expires_at": datetime.now() - timedelta(seconds=10)
}

access_service("Moodle", expired_token)


# =====================================================
# PART C: IDENTITY FEDERATION
# =====================================================

print("\n========== PART C: IDENTITY FEDERATION ==========")


# University A is the home organization
HOME_IDP = "University_A"

# University B provides the external service
EXTERNAL_SP = "University_B_Library"

# University B trusts University A
TRUSTED_ISSUERS = {
    "University_A"
}


# -----------------------------------------------------
# 1. CREATE AN IDENTITY ASSERTION
# -----------------------------------------------------

def create_assertion(
    user_id,
    issuer,
    audience,
    expiration
):
    """
    Create a simplified identity assertion
    containing user ID, issuer, audience and expiration.
    """

    assertion = {
        "user_id": user_id,
        "issuer": issuer,
        "audience": audience,
        "expiration": expiration
    }

    return assertion


# -----------------------------------------------------
# 2. VALIDATE THE IDENTITY ASSERTION
# -----------------------------------------------------

def validate_assertion(assertion):
    """
    The Service Provider accepts an assertion only if:
    1. The issuer is trusted.
    2. The audience matches the service.
    3. The assertion has not expired.
    """

    if not isinstance(assertion, dict):
        print("Federation DENIED: Invalid assertion.")
        return False

    required_fields = {
        "user_id",
        "issuer",
        "audience",
        "expiration"
    }

    if not required_fields.issubset(assertion):
        print("Federation DENIED: Missing assertion fields.")
        return False

    # Check trusted issuer
    if assertion["issuer"] not in TRUSTED_ISSUERS:
        print("Federation DENIED: Unknown issuer.")
        return False

    # Check audience
    if assertion["audience"] != EXTERNAL_SP:
        print("Federation DENIED: Incorrect audience.")
        return False

    # Check expiration
    if datetime.now() >= assertion["expiration"]:
        print("Federation DENIED: Assertion has expired.")
        return False

    print("Federation ACCEPTED.")
    print("User ID:", assertion["user_id"])

    return True


# -----------------------------------------------------
# 3. TEST VALID ASSERTION
# -----------------------------------------------------

print("\n--- Test 1: Valid Identity Assertion ---")

valid_assertion = create_assertion(
    user_id="student01",
    issuer="University_A",
    audience="University_B_Library",
    expiration=datetime.now() + timedelta(minutes=5)
)

validate_assertion(valid_assertion)


# -----------------------------------------------------
# 4. TEST UNKNOWN ISSUER
# -----------------------------------------------------

print("\n--- Test 2: Unknown Issuer ---")

unknown_issuer_assertion = create_assertion(
    user_id="student01",
    issuer="Unknown_University",
    audience="University_B_Library",
    expiration=datetime.now() + timedelta(minutes=5)
)

validate_assertion(unknown_issuer_assertion)


# -----------------------------------------------------
# 5. TEST INCORRECT AUDIENCE
# -----------------------------------------------------

print("\n--- Test 3: Incorrect Audience ---")

incorrect_audience_assertion = create_assertion(
    user_id="student01",
    issuer="University_A",
    audience="Wrong_Service",
    expiration=datetime.now() + timedelta(minutes=5)
)

validate_assertion(incorrect_audience_assertion)


# -----------------------------------------------------
# 6. TEST EXPIRED ASSERTION
# -----------------------------------------------------

print("\n--- Test 4: Expired Assertion ---")

expired_assertion = create_assertion(
    user_id="student01",
    issuer="University_A",
    audience="University_B_Library",
    expiration=datetime.now() - timedelta(minutes=5)
)

validate_assertion(expired_assertion)


# =====================================================
# END OF EXERCISE 04
# =====================================================

print("\n========== END OF EXERCISE 04 ==========")
