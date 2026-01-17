import datetime

FILE_NAME = "attendance_data.txt"

# -----------------------------
# Function: Mark Attendance
# -----------------------------
def mark_attendance():
    name = input("Enter student name: ").strip()
    status = input("Enter status (P/A): ").upper().strip()
    date = datetime.date.today()

    if not name:
        print("❌ Name cannot be empty")
        return

    if status not in ["P", "A"]:
        print("❌ Invalid status! Use P or A")
        return

    with open(FILE_NAME, "a") as file:
        file.write(f"{date},{name},{status}\n")

    print("✅ Attendance marked successfully")

# -----------------------------
# Function: Attendance Report
# -----------------------------
def attendance_report():
    records = {}

    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                parts = line.strip().split(",")

                if len(parts) != 3:
                    continue

                _, name, status = parts

                if name not in records:
                    records[name] = {"P": 0, "A": 0}

                if status in ["P", "A"]:
                    records[name][status] += 1

        if not records:
            print("❌ No attendance records found")
            return

        print("\n📊 ATTENDANCE REPORT")
        print("Name       | Present | Absent | Percentage")
        print("--------------------------------------------")

        for name, data in records.items():
            total = data["P"] + data["A"]
            percent = (data["P"] / total) * 100 if total > 0 else 0
            print(f"{name:<10} | {data['P']:^7} | {data['A']:^6} | {percent:6.2f}%")

    except FileNotFoundError:
        print("❌ Attendance file not found")

# -----------------------------
# Main Menu
# -----------------------------
def main():
    while True:
        print("\n--- ATTENDANCE MANAGEMENT SYSTEM ---")
        print("1. Mark Attendance")
        print("2. View Attendance Report")
        print("3. Exit")

        choice = input("Choose option (1-3): ").strip()

        if choice == "1":
            mark_attendance()
        elif choice == "2":
            attendance_report()
        elif choice == "3":
            print("👋 Exiting system")
            break
        else:
            print("❌ Invalid choice")

# -----------------------------
# Program Start Point
# -----------------------------
if __name__ == "__main__":
    main()
