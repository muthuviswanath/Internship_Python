def log(level):
    def decorator(func):
        def wrapper(*args, **kwargs):
            print(f"[{level}] Executing {func.__name__}")
            return func(*args, **kwargs)
        return wrapper
    return decorator

@log("INFO")
def process():
    print("Connecting to the database...")

process()