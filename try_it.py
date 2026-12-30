from log_summary import summarize

print(summarize(lines=["2026-11-12 09:00:00 ERROR disk full"]))
print(summarize(lines=[]))
print(summarize(lines=["", "2026-11-12 09:00:00"]))
print(summarize(lines=["2026-11-12 09:00:00 INFO ERROR cleared"]))
print(summarize(["2026-11-12 09:00:00 INFO: started"]))
print(summarize(["2026-11-12 09:00:00 DEBUG test"]))