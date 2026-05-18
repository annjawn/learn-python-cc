"""
Exercise 5: Error Handling
===========================
Objective: Use try/except to handle errors gracefully.
Programs crash when something unexpected happens.
Error handling lets you catch the problem and respond instead of crashing.

Run with: uv run python curriculum/module3-intermediate-python/exercises/ex05_error_handling.py
"""


# ------------------------------------------------------------------
# PART 1: What crashes look like (run each, observe the error type)
# ------------------------------------------------------------------

# Uncomment one at a time to see the error:
# print(int("abc"))         # ValueError
# print(10 / 0)             # ZeroDivisionError
# print(open("ghost.txt"))  # FileNotFoundError
# print([1,2,3][99])        # IndexError


# ------------------------------------------------------------------
# PART 2: Catching specific errors
# ------------------------------------------------------------------

def safe_divide(a, b):
    """Divides a by b without crashing if b is 0."""
    # TODO: try the division
    # TODO: except ZeroDivisionError: print "Can't divide by zero!" return None
    # TODO: return the result if successful
    pass


print(safe_divide(10, 2))   # Should print 5.0
print(safe_divide(10, 0))   # Should print the error message, return None


# ------------------------------------------------------------------
# PART 3: Handling user input errors
# ------------------------------------------------------------------

def get_score_from_user():
    """Asks the user for a score (integer). Keeps asking if input is invalid."""
    while True:
        raw = input("Enter your score: ")
        # TODO: try to convert raw to int
        # TODO: except ValueError: print "That's not a number, try again."
        # TODO: if successful, return the integer
    pass


score = get_score_from_user()
print(f"Your score: {score}")


# ------------------------------------------------------------------
# PART 4: File errors
# ------------------------------------------------------------------

def load_scores_safely(filename):
    """Loads scores from a file. Returns empty dict if file doesn't exist."""
    # TODO: try to open and read the file
    # TODO: except FileNotFoundError: print "No scores file yet." return {}
    # TODO: return the parsed dict on success
    pass


scores = load_scores_safely("high_scores.txt")    # might exist from ex01
scores2 = load_scores_safely("nonexistent.txt")  # definitely doesn't exist


# ------------------------------------------------------------------
# PART 5: finally — always runs, even if there's an error
# ------------------------------------------------------------------

def read_file_with_cleanup(filename):
    """Demonstrates finally: the cleanup code ALWAYS runs."""
    f = None
    try:
        f = open(filename, "r")
        content = f.read()
        print(f"Read {len(content)} characters")
    except FileNotFoundError:
        print(f"File not found: {filename}")
    finally:
        # This block runs whether we succeeded or failed
        if f:
            f.close()
            print("File closed.")
        print("Done attempting to read the file.")


read_file_with_cleanup("high_scores.txt")
read_file_with_cleanup("fakefile.txt")


# Challenge: Write a function that asks the user to type a filename,
# tries to read it, prints the first 3 lines if it exists,
# or prints a friendly message if it doesn't.
