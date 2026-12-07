import json
from datetime import date
from pathlib import Path

DATA_FILE = Path("sample_sessions.json")


def load_data() -> dict:
    if not DATA_FILE.exists():
        return {"weekly_goal_minutes": 600, "sessions": []}
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_data(data: dict) -> None:
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def add_session(data: dict) -> None:
    subject = input("Subject: ").strip()
    if not subject:
        print("Invalid subject.")
        return

    try:
        minutes = int(input("Duration (minutes): "))
        focus = int(input("Focus score (1-5): "))
        if minutes <= 0 or not (1 <= focus <= 5):
            raise ValueError
    except ValueError:
        print("Invalid input. Enter valid numbers.")
        return

    data["sessions"].append(
        {
            "date": str(date.today()),
            "subject": subject,
            "duration_minutes": minutes,
            "focus_score": focus,
        }
    )
    save_data(data)
    print(f"Saved: {subject} ({minutes} min).\n")


def show_summary(data: dict) -> None:
    sessions = data.get("sessions", [])
    if not sessions:
        print("No sessions logged yet.\n")
        return

    total_minutes = sum(s["duration_minutes"] for s in sessions)
    goal = data.get("weekly_goal_minutes", 600)
    progress = min(100.0, round((total_minutes / goal) * 100, 1))

    by_subject: dict[str, list[int]] = {}
    for s in sessions:
        by_subject.setdefault(s["subject"], []).append(s["duration_minutes"])

    print("\n=== Study Summary ===")
    print(f"Total time: {total_minutes} min ({round(total_minutes / 60, 1)} hours)")
    print(f"Weekly goal progress ({goal} min): {progress}%\n")

    for subj, durations in by_subject.items():
        print(f"- {subj}: {sum(durations)} min ({len(durations)} sessions)")
    print()


def main() -> None:
    data = load_data()
    while True:
        print("1. View stats")
        print("2. Add session")
        print("3. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            show_summary(data)
        elif choice == "2":
            add_session(data)
        elif choice == "3":
            break
        else:
            print("Unknown option.\n")


if __name__ == "__main__":
    main()
