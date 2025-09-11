import secrets

def otp_generator(count):
    for _ in range(count):
        yield secrets.randbelow(900000) + 100000 #return nahi,yield!

for otp in otp_generator(3):
    print("Your OTP:", otp)
