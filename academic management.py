# academic_management.py

from pathlib import Path


class AcademicManagementSystem:
    def __init__(self, directory_path):
        # Store directory path
        self.directory_path = Path(directory_path)

        # Create directory if it does not exist
        self.directory_path.mkdir(parents=True, exist_ok=True)

        # Define file path
        self.file_path = self.directory_path / "students.txt"

    def store_student_info(self, reg_no, name, level):
        # Open file in append mode
        with self.file_path.open("a", encoding="utf-8") as file:
            file.write(f"RegNo: {reg_no}\n")
            file.write(f"Name: {name}\n")
            file.write(f"Level: {level}\n")
            file.write("------------------\n")

        print("Student record saved successfully.")

    def read_student_info(self):
        # Check if file exists
        if not self.file_path.exists():
            print("No student records found.")
            return

        # Read and display content
        with self.file_path.open("r", encoding="utf-8") as file:
            content = file.read()
            print("\nStored Student Records:")
            print(content)


# Create object and pass directory path
ams = AcademicManagementSystem("student_data")

# Store at least two student records
ams.store_student_info("2023001", "TUYISHIMIRE Sandrine", "100")
ams.store_student_info("2023002", "TUYISHIMIRE Sandrine", "200")

# Display all stored records
ams.read_student_info()