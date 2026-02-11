import string
import random
import time
from Constants import *

def generate_short_code(length=6):
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))

def validate_click():
    time.sleep(FRAUD_VALIDATION_WAIT_TIME) # Simulate 100ms delay
    return True
