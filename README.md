# Log Summarizer

A python script to count up the number of log levels (INFO, WARN, ERR) and group together any repeating errors in a log file.

I built this from some of the mail-server log checking I do at work. It’s my first steps into DevOps and MLOps. The sample log below is just made-up data.

## What it does

1. Reads `sample.log` line by line.
2. Uses the 3rd word on the line as the log level.
3. Counts the amount of INFO, WARN and ERR lines.
4. Groups all the different ERR messages together and counts them.
5. Skips any lines that are empty or not fully formed rather than crashing.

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
Tests: Run the tests with pytest
