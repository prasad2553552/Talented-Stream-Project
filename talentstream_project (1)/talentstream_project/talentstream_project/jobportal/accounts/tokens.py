# Simple OTP generator - in production use stronger mechanism or a 3rd-party service
import random

OTP_STORE = {}  # in-memory mapping {email: otp}. For demo only.

def generate_otp(email):
    otp = f"{random.randint(100000, 999999)}"
    OTP_STORE[email] = otp
    return otp

def verify_otp(email, otp):
    return OTP_STORE.get(email) == otp