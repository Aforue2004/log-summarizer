from log_summary import summarize

def test_one_error():
    result = summarize(["2026-11-12 09:00:00 ERROR disk full"])
    assert result == ({"INFO": 0, "WARNING": 0, "ERROR": 1}, {"disk full": 1})
    
def test_empty_list():
    result = summarize([])
    assert result == ({"INFO": 0, "WARNING": 0, "ERROR": 0}, {})

def test_short_lines_are_skipped():
    result = summarize(["2026-11-12 09:00:00"])
    assert result == ({'INFO': 0, 'WARNING': 0, 'ERROR': 0}, {})

def test_info_line_mentioning_error():
    result = summarize(["2026-11-12 09:00:00 INFO ERROR cleared"])
    assert result == ({'INFO': 1, 'WARNING': 0, 'ERROR': 0}, {})
    
def test_colon_after_level():
    result = summarize(["2026-11-12 09:00:00 INFO: started"])
    assert result == ({'INFO': 1, 'WARNING': 0, 'ERROR': 0}, {})
    
def test_unknown_level_ignored():
    result = summarize(["2026-11-12 09:00:00 DEBUG test"])
    assert result == ({'INFO': 0, 'WARNING': 0, 'ERROR': 0}, {})