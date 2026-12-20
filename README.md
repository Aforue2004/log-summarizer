# Log Summarizer

Python script that counts log levels (INFO, WARNING, ERROR) and groups repeated error messages in a log file.

I built it from the kind of mail-server log checks I do at work, as my first step towards DevOps and MLOps automation. The sample log is made-up data.

## What it does

1. Reads `sample.log` line by line.
2. Takes the third word of each line as the log level.
3. Counts how many lines are INFO, WARNING and ERROR.
4. Collects each unique ERROR message and counts how often it appears.
5. Skips blank or incomplete lines instead of crashing.

## Log format it expects

```
2026-11-11 08:15:02 ERROR mailcow: SMTP auth failed for user test
```

The level must be the third word. A colon after the level (for example `INFO:`) is handled.

## How to run

```
python log_summary.py
```

Needs Python 3 and nothing else. Built and tested on Python 3.11.

## Example output

```
{'INFO': 6, 'WARNING': 3, 'ERROR': 4}
mailcow: SMTP auth failed for user test -> 4
```

## What I learned

- Reading files safely with `with open(...)`.
- Dictionaries as counters.
- Why checking only the level field is more reliable than searching the whole line for a word. A line like `INFO ... earlier ERROR cleared` was being counted twice with my first version.
- Guarding against empty lines before indexing into a list.

## Limitations

- The file name is fixed in the code.
- It only understands this one log format.

## Next steps

- [ ] Read the file name from the command line
- [ ] Save the summary as JSON
- [ ] Add a few tests
- [ ] Run it inside a Docker container
- [ ] Run the tests automatically with GitHub Actions
