def summarize(lines):
    counts = {"INFO": 0, "WARNING": 0, "ERROR": 0}
    errors = {}


    for line in lines:
        parts = line.split()
        if len(parts) < 3:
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
    return counts, errors

if __name__ == "__main__":
    with open('sample.log', "r") as lines:
        counts, errors = summarize(lines)
        print(counts)
        for message, count in errors.items():
            print(f"{message} -> {count}")
        print(summarize(lines))