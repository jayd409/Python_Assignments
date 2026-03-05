import re

def parse_encoded_string(encoded):
    parts = re.split("0+", encoded)
    result = {
        "first_name": parts[0],
        "last_name": parts[1],
        "id": parts[2]
    }
    return result

encoded_string = "Robert000Smith000123"
output = parse_encoded_string(encoded_string)
print("Input:", encoded_string)
print("Output:", output)