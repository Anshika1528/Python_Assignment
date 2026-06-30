import time

def retry(retries=4):

    def decorator(func):

        def wrapper(*args, **kwargs):

            for attempt in range(retries):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    print("Retry", attempt + 1)
                    time.sleep(1)

            raise Exception("Maximum retries exceeded")

        return wrapper

    return decorator

count = 0

@retry(4)
def test():
    global count
    count += 1

    if count < 3:
        raise ValueError("Error")

    return "Success"

print(test())