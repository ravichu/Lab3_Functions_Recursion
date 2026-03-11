CONTROL_NUM = 7
FAVORITE_ARTIST = "DRAKE"


def monitor(func):
    def wrapper(*args, **kwargs):
        print("Processing Started")
        result = func(*args, **kwargs)
        print("Processing Completed")
        return result
    return wrapper


def signal_shutdown(power):

    if power == 0:
        return 1

    return 1 + signal_shutdown(power - 1)


def play_count_stream(limit):

    total = 0
    count = 0

    for i in range(limit):
        plays = i * i
        total += plays
        count += 1
        yield plays

    print("Total Plays:", total)
    print("Records Processed:", count)


@monitor
def run_stream():

    limit = CONTROL_NUM + len(FAVORITE_ARTIST)

    for value in play_count_stream(limit):
        print(value)