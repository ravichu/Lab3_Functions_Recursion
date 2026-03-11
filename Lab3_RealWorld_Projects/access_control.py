CONTROL_NUM = 7
FAVORITE_ARTIST = "DRAKE"

def compute_access_level(control):
    return control * 3 + len(FAVORITE_ARTIST)

def validate_access(level):
    threshold = CONTROL_NUM * 5
    return level >= threshold

def audit_log(func):
    def wrapper(*args, **kwargs):
        print("Authorization Started")
        result = func(*args, **kwargs)
        print("Authorization Completed")
        return result
    return wrapper

@audit_log
def signal_shutdown(power):

    if power == 0:   # base case
        print("Signal fully terminated")
        return 1

    print("Signal strength:", power)

    return 1 + signal_shutdown(power - 1)

@audit_log
def authorize():
    level = compute_access_level(CONTROL_NUM)

    if validate_access(level):
        return "ACCESS GRANTED"
    else:
        return "ACCESS DENIED"