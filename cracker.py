import string
import itertools
import time

def dictionary_crack(target):
    start = time.time()
    try:
        with open('sample_passwords/common_passwords.txt', 'r') as file:
            for line in file:
                guess = line.strip()
                if guess == target:
                    end = time.time()
                    return {
                        "result": guess,
                        "method": "Dictionary Attack",
                        "time_taken": int((end - start) * 1000)
                    }
    except FileNotFoundError:
        return {
            "result": "Password list not found",
            "method": "Dictionary Attack",
            "time_taken": 0
        }

    end = time.time()
    return {
        "result": "Not found",
        "method": "Dictionary Attack",
        "time_taken": int((end - start) * 1000)
    }

def brute_force_crack(target):
    start = time.time()
    charset = string.ascii_letters + string.digits
    for length in range(1, 6):
        for attempt in itertools.product(charset, repeat=length):
            guess = ''.join(attempt)
            if guess == target:
                end = time.time()
                return {
                    "result": guess,
                    "method": "Brute Force",
                    "time_taken": int((end - start) * 1000)
                }
    end = time.time()
    return {
        "result": "Not found",
        "method": "Brute Force",
        "time_taken": int((end - start) * 1000)
    }
