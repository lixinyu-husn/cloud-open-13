# Cloud Result: v52-27

- status: **failed**
- finished: 2026-12-30T03:31:23+00:00
- duration: 0.06s
- files: 1

## Files
- `job.py` (11036 bytes)

## Log tail

```

[stderr]
Traceback (most recent call last):
  File "/home/runner/work/cloud-open-13/cloud-open-13/results/v52-27/job.py", line 199, in <module>
    SPEC = {"domain": "web_archive_movies", "category": "video", "base": "https://archive.org/advancedsearch.php?q=mediatype%3Amovies+AND+{q}&fl[]=identifier,title,description&rows=100&page={p}&output=json", "kind": "json_path", "path": "response.docs", "regex": {"id": "identifier", "title": "title", "summary": "description", "url": "identifier"}, "fields": {}, "queries": ["AI", "science", "documentary"], "pages": 3, "cloud": true, "bot": false, "prefix": "", "opts": {}, "note": ""}
                                                                                                                                                                                                                                                                                                                                                                                                                                              ^^^^
NameError: name 'true' is not defined. Did you mean: 'True'?

```