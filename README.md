# Wrong Total Test

**The problem:** AI can write a report that sounds sure, even when the total in it is wrong.

**The test:** a local AI model gets 30 sales numbers and writes a short report. Then normal code adds the same numbers and shows the difference.

It runs on your own laptop with a free local AI model. No API key. All numbers are made up.

## Set up (one time)

1. Install [Ollama](https://ollama.com/download), then download the model:
   ```
   ollama pull qwen3:4b-instruct
   ```
2. Install the Python tools (Python 3.11 or newer):
   ```
   python3 -m venv ~/agent-videos
   ~/agent-videos/bin/pip install -r requirements.txt
   ```

## Run it

```
~/agent-videos/bin/python total_test.py
```

It also saves `sales.xlsx`, so you can check the real total in Excel with `=SUM(B2:B31)`.

Your result can be different. Another model, or the same model on another day, may get the total right. That is why you should always check.

## The safe way

1. Let Excel or code do the maths.
2. Give the finished total to the AI.
3. Ask the AI only to explain it in simple words.

## Links

- Books: https://www.amazon.com/stores/Munmun-Das/author/B0GQ6P774D
- LinkedIn: https://www.linkedin.com/in/dr-munmun-das-5aa05316/
- Website: https://moons2star.in
