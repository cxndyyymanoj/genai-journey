from dotenv import dotenv_values

values = dotenv_values(".env")
for name in values:
    print(repr(name), "has a value:", bool(values[name]))