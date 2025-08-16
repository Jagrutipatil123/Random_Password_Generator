import random
import string

pass_len = 8
charvalues = string.ascii_letters + string.digits + string.punctuation


password = "".join([random.choice(charvalues)for i in range(pass_len)])


print("YOUR RANDOM PASSWORD IS :", password)