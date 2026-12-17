import json
from pathlib import Path
from urllib.request import Request, urlopen

folder = Path(__file__).parent

# Read model settings
settings = {}

for line in (folder / ".env").read_text().splitlines():
    if "=" in line:
        key, value = line.split("=", 1)
        settings[key.strip()] = value.strip()


def ask_model(question):
    data = {
        "model": settings["MODEL_NAME"],
        "messages": [
            {"role": "user", "content": question}
        ],
        "stream": False,
        "think": False,
        "options": {"temperature": 0}
    }

    request = Request(
        settings["MODEL_URL"],
        data=json.dumps(data).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )

    with urlopen(request, timeout=300) as response:
        result = json.load(response)

    return result["message"]["content"]


def main():
    questions = json.loads(
        (folder / "questions.json").read_text(encoding="utf-8")
    )

    answers = []

    for number, item in enumerate(questions, start=1):
        print(f"Answering question {number} of {len(questions)}...", flush=True)

        question = item["question"]
        answer = ask_model(question)

        answers.append({
            "question": question,
            "answer": answer
        })

    (folder / "baseline_answers.json").write_text(
        json.dumps(answers, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )

    print("Completed! Answers saved to baseline_answers.json.")


if __name__ == "__main__":
    main()