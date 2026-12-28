# Chapter 3: exercise answers

1. **Read the list.** Use `--method resources/read --uri tea://list`.
2. **Add chamomile.** See `exercise_2.py`. The tool, the `tea://list` resource and the tool's error message all change, because all three read the same `TEAS` dictionary.
3. **`"args": ["tea_server.py"]`.** The app doesn't start the server from their folder, so it can't find the file. They need the full path.
4. **The administrator key.** Which features need it? Is there a key with fewer permissions? Where is the key stored, and is it sent anywhere? If only one feature needs it, leave that feature off.
