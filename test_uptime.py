from uptime import probe
def test_bad_host():
    r=probe("https://nonexistent.invalid.example",timeout=3)
    assert r["up"] is False
