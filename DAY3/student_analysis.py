import csv
from pathlib import Path


def analyze_students() -> None:

    names = []
    marks_list = []

    try:
        file_path = Path(__file__).parent / "students.csv"

        with open(file_path, "r") as file:

            reader = csv.DictReader(file)

            if reader.fieldnames is None or not {"name", "marks"}.issubset(reader.fieldnames):
                raise KeyError("Required columns 'name' and 'marks' are missing.")

            for row in reader:

                try:
                    name = row["name"]
                    marks = float(row["marks"])

                    names.append(name)
                    marks_list.append(marks)

                except KeyError:
                    print("Missing student information in CSV.")

                except ValueError:
                    print("Invalid marks found. Skipping this record.")

        if marks_list:

            average = sum(marks_list) / len(marks_list)
            highest = max(marks_list)
            lowest = min(marks_list)

            print("\n===== STUDENT ANALYSIS =====")

            for name, marks in zip(names, marks_list):
                print(f"{name}: {marks}")

            print(f"\nAverage Marks: {average:.2f}")
            print(f"Highest Marks: {highest}")
            print(f"Lowest Marks: {lowest}")

        else:
            print("No valid student records found.")

    except FileNotFoundError:
        print("students.csv file not found.")

    except KeyError as error:
        print("CSV Error:", error)

    finally:
        print("\nStudent analysis process completed.")