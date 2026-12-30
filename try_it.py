from log_summary import summarize

print(summarize(lines=["2026-11-12 09:00:00 ERROR disk full"]))
print(summarize(lines=[]))
print(summarize(lines=["", "2026-11-12 09:00:00"]))
print(summarize(lines=["2026-11-12 09:00:00 INFO ERROR cleared"]))
print(summarize(["2026-11-12 09:00:00 INFO: started"]))
print(summarize(["2026-11-12 09:00:00 DEBUG test"]))


# Assert the code 
assert summarize([]) == ({"INFO": 0, "WARNING": 0, "ERROR": 0}, {})
print("test 1 passed")

assert summarize(["2026-11-12 09:00:00 ERROR disk full"]) == ({'INFO': 0, 'WARNING': 0, 'ERROR': 1}, {'disk full': 1})
print("test 2 passed")

assert summarize(["2026-11-12 09:00:00 INFO ERROR cleared"]) == ({'INFO': 1, 'WARNING': 0, 'ERROR': 0}, {})
print("test 3 passed")