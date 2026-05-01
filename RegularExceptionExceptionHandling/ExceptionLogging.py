def log_exception():
    try:
        x = int("abc")  # Example error
    except Exception as e:
        with open("error.log", "a") as f:
            f.write(f"{type(e).__name__}: {e}\n")

log_exception()