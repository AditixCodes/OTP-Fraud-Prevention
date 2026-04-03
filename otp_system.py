import random
import time

class OTPSystem:
    def __init__(self):
        self.otp = None
        self.expiry_time = None
        self.max_attempts = 3
        self.attempts = 0
        self.used = False

    def generate_otp(self):
        self.otp = str(random.randint(100000, 999999))
        self.expiry_time = time.time() + 30
        self.attempts = 0
        self.used = False
        print(f"OTP sent to user: {self.otp}")  # demo only

    def verify_otp(self, entered_otp):
        if self.used:
            return "OTP already used."

        if time.time() > self.expiry_time:
            return "OTP expired."

        if self.attempts >= self.max_attempts:
            return "Too many failed attempts. Try again later."

        self.attempts += 1

        if entered_otp == self.otp:
            self.used = True
            return "OTP verified successfully."
        else:
            return f"Invalid OTP. Attempts left: {self.max_attempts - self.attempts}"

    def fraud_check(self, request_count, unusual_device=False, unusual_location=False):
        if request_count > 5 or unusual_device or unusual_location:
            return "High risk detected. Ask for extra verification."
        return "Risk normal."

system = OTPSystem()
system.generate_otp()

print(system.fraud_check(request_count=2, unusual_device=False, unusual_location=False))

user_input = input("Enter OTP: ")
print(system.verify_otp(user_input))
