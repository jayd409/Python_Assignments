def run_length_encode(text):
    if len(text) == 0:
        return ""

    result = ""
    count = 1

    for i in range(1, len(text)):
        if text[i] == text[i - 1]:
            count = count + 1
        else:
            result = result + text[i - 1] + str(count)
            count = 1

    result = result + text[-1] + str(count)
    return result

input_string = "wwwwaaadebbbbbw"
output = run_length_encode(input_string)
print("Input:", input_string)
print("Output:", output)