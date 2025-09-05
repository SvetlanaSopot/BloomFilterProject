import random
import string

# let generate N unique file names
def generate_file_names(n):
    file_names = set()  # need only unique names
    while len(file_names) < n:
        name = ''.join(random.choices(string.ascii_letters + string.digits, k=255))
        file_names.add(name)
    return list(file_names)