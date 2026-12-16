
"""
Lab 3 - Exercise 02
Authentication Methods

This program implements:
1. Password-Based Authentication
2. One-Time Password (OTP)
3. Multi-Factor Authentication (MFA)
"""

import hashlib
import secrets
import hmac


# =====================================================
# PART A: PASSWORD-BASED AUTHENTICATION
# =====================================================

print("\n========== PART A: PASSWORD AUTHENTICATION ==========")

# Number of PBKDF2 iterations
ITERATIONS = 200_000


def create_account(password):
    """Create an account using a random salt and password hash."""

    salt = secrets.token_bytes(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        ITERATIONS
    )

    # Store only the salt and password hash
    return {
        "salt": salt,
        "password_hash": password_hash
    }


def verify_password(password, account):
    """Verify a password without storing the original password."""

    new_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        account["salt"],
        ITERATIONS
    )

    return hmac.compare_digest(
        new_hash,
        account["password_hash"]
    )


# Create a fictitious account
username = "Student01"
test_password = "LabPassword123"

account = create_account(test_password)

print("Account created for:", username)
print("Password hash stored successfully.")
print("Original password is not stored.")

# Test correct password
print("\nCorrect password test:",
      verify_password("LabPassword123", account))

# Test incorrect password
print("Incorrect password test:",
      verify_password("WrongPassword", account))


# =====================================================
# PART B: ONE-TIME PASSWORD (OTP) SIMULATION
# =====================================================

print("\n========== PART B: OTP SIMULATION ==========")


class OTPVerification:
    """Generate and verify a one-time six-digit code."""

    def __init__(self):
        self.code = f"{secrets.randbelow(1_000_000):06d}"
        self.used = False
        self.attempts = 0
        self.max_attempts = 3

    def verify(self, user_code):
        """Verify the OTP with a maximum of three attempts."""

        if self.used:
            print("OTP rejected: This code has already been used.")
            return False

        if self.attempts >= self.max_attempts:
            print("OTP rejected: Maximum attempts reached.")
            return False

        self.attempts += 1

        if hmac.compare_digest(str(user_code), self.code):
            self.used = True
            print("OTP verification successful.")
            return True

        print("Incorrect OTP.")
        return False

    def verify_interactively(self):
        """Ask the user to enter the OTP."""

        print("A verification code has been sent.")
        print("(Simulation code:", self.code, ")")

        for attempt in range(self.max_attempts):

            user_code = input("Enter your 6-digit OTP: ")

            if self.verify(user_code):
                return True

            remaining = self.max_attempts - self.attempts

            if remaining > 0:
                print("Attempts remaining:", remaining)

        print("OTP verification failed.")
        return False


# Generate and test OTP
otp = OTPVerification()

otp_success = otp.verify_interactively()

# Test rejection of second use
print("\nTesting OTP second use:")

if otp_success:
    print("Second use accepted:", otp.verify(otp.code))
else:
    print("No successful OTP was available for reuse testing.")


# =====================================================
# PART C: MULTI-FACTOR AUTHENTICATION (MFA)
# =====================================================

print("\n========== PART C: MFA SIMULATION ==========")


def authenticate_mfa(password, otp_inputs, case_name):
    """
    Grant access only if both password and OTP are correct.
    The OTP inputs are simulated for testing purposes.
    """

    print("\n" + case_name)

    # Generate a new OTP
    otp = OTPVerification()

    print("Generated OTP (simulation):", otp.code)

    # Verify password
    password_valid = verify_password(password, account)

    print("Password verification:",
          "SUCCESS" if password_valid else "FAILED")

    # Verify OTP
    otp_valid = False

    for user_code in otp_inputs[:3]:

        if otp.verify(user_code):
            otp_valid = True
            break

    print("OTP verification:",
          "SUCCESS" if otp_valid else "FAILED")

    # Both factors must be correct
    if password_valid and otp_valid:
        print("MFA Result: ACCESS GRANTED")
        return True

    print("MFA Result: ACCESS DENIED")
    return False


# Test Case 1: Correct password and correct OTP

test_otp_1 = OTPVerification()

authenticate_mfa(
    "LabPassword123",
    [test_otp_1.code],
    "Test 1: Correct password and correct OTP"
)


# Test Case 2: Correct password and incorrect OTP

test_otp_2 = OTPVerification()

wrong_otp = (
    "000000" if test_otp_2.code != "000000" else "000001"
)

authenticate_mfa(
    "LabPassword123",
    [wrong_otp, wrong_otp, wrong_otp],
    "Test 2: Correct password and incorrect OTP"
)


# Test Case 3: Incorrect password and correct OTP

test_otp_3 = OTPVerification()

authenticate_mfa(
    "WrongPassword",
    [test_otp_3.code],
    "Test 3: Incorrect password and correct OTP"
)


# =====================================================
# END OF EXERCISE 02
# =====================================================

print("\n========== END OF EXERCISE 02 ==========")
