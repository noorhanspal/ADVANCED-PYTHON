import secrets

def generate_secure_otp():
    # cryptographically strong 6-digit OTP
    return secrets.randbelow(900000) + 100000

print("Your Secure OTP is:", generate_secure_otp())
