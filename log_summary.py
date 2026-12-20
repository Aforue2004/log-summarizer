counts = {"INFO": 0, "WARNING": 0, "ERROR": 0}
errors = {}

with open ('sample.log', "r") as f:
    for line in f:
        parts = line.split()
        len_value = len(parts)
        if len_value < 3:
            continue 
        level = parts[2].strip(":")
        message = " ".join(parts[3:])
        if level == "ERROR":
            counts["ERROR"] += 1
        elif level == "WARNING":
            counts["WARNING"] += 1
        elif level == "INFO":
            counts["INFO"] += 1
            
            
        if level == "ERROR" and message != "":
            if message in errors:
                errors[message] += 1
            else:
                errors[message] = 1 

print(counts)
for error, message in errors.items():
    print(f"{error} -> {message}")