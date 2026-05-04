import sys
import os
import csv
import getpass
import base64

# ─── File Paths ────────────────────────────────────────────────────────────────
MODULES_CSV = "Modules.csv"
STUDENT_CSV = "Student.csv"

MODULES_FIELDS = [
    "module_name",
    "module_grade_percentage",
    "module_credits",
    "module_grade_point",
    "module_letter_grade",
    "module_result",
]

STUDENT_FIELDS = [
    "student_id",
    "student_name",
    "student_programme",
    "student_current_semester",
    "student_required_num_of_credits",
    "student_target_gpa",
]

# ─── Save / Load ───────────────────────────────────────────────────────────────

def save_modules(modules_list):
    """Write modules_list to Modules.csv."""
    with open(MODULES_CSV, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=MODULES_FIELDS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(modules_list)

def load_modules():
    """Return modules_list loaded from Modules.csv, or [] if missing."""
    if not os.path.exists(MODULES_CSV):
        return []
    with open(MODULES_CSV, newline="") as f:
        reader = csv.DictReader(f)
        modules_list = []
        for row in reader:
            modules_list.append({
                "module_name":             row["module_name"],
                "module_grade_percentage": int(row["module_grade_percentage"]),
                "module_credits":          int(row["module_credits"]),
                "module_grade_point":      float(row["module_grade_point"]),
                "module_letter_grade":     row["module_letter_grade"],
                "module_result":           row["module_result"],
            })
    return modules_list

def save_student(student_info):
    """Write student_info as a single record to Student.csv."""
    with open(STUDENT_CSV, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=STUDENT_FIELDS, extrasaction="ignore")
        writer.writeheader()
        writer.writerow(student_info)

def load_student():
    """Return student_info dict loaded from Student.csv, or {} if missing."""
    if not os.path.exists(STUDENT_CSV):
        return {}
    with open(STUDENT_CSV, newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            return {
                "student_id":                    row["student_id"],
                "student_name":                  row["student_name"],
                "student_programme":             row["student_programme"],
                "student_current_semester":      row["student_current_semester"],
                "student_required_num_of_credits": int(row["student_required_num_of_credits"]),
                "student_target_gpa":            float(row["student_target_gpa"]),
            }
    return {}

def clear():
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')

def module_management(modules_list):
    header = "=" * 24
    title = "Module Management"
    options = [
        "1. Add module",
        "2. Update existing module",
        "3. Delete exsting module",
        "4. Return to Dashboard"
    ]

    menu = (
        f"{header}\n"
        f"{title}\n"
        f"{header}\n"
        f"What would you like to do?\n"
        f"{'\n'.join(options)}\n\n"
        f"Enter response here: "
    )

    clear()
    while True:
        try:
            clear()
            response = int(input(menu))

            if response == 1:
                add_module(modules_list)
            elif response == 2:
                update_module(modules_list)
            elif response == 3:
                delete_module(modules_list)
            elif response == 4:
                return
            else:
                print("Error: Invalid response\n") # handles when input is integer but not valid
        except ValueError:
            clear()
            print("Error: Invalid response\n") # handles when input is not integer
        
def add_module(modules_list):
    header = "=" * 32
    title = "Add module"
    heading = (
        f"{header}\n"
        f"{title}\n"
        f"{header}"
    )
    
    clear()
    while True:
        try:
            print(heading)

            module_name = input("Enter module name or enter 'done' once complete: ")
            if module_name == 'done':
                break

            module_credits = int(input(f"Enter the number of credits '{module_name}' is worth: "))
            module_grade_percentage = int(input(f"Enter your percentage grade for '{module_name}': "))
            is_deferred = input(f"Was this module deferred i.e. coursework incomplete (y/n): ")

            # Data validation
            clear()
            if 1 <= module_credits <= 4 and 0 <= module_grade_percentage <= 100 and (is_deferred == "y" or is_deferred == "n"):
                print(f"Added: {module_name} with {module_credits} number of credits and {module_grade_percentage}%\n")

                module_grade_point = get_grade_point(module_grade_percentage)
                module_letter_grade = get_letter_grade(module_grade_percentage)

                if is_deferred == "y":
                    module_result = "deferred"
                elif is_deferred == "n":
                    module_result = get_pass_or_fail_result(module_grade_percentage)

                if is_deferred != "y" and is_deferred != "n":
                    print("Error: Invalid value given for whether module is deferred\n")
                    continue

                module_info = {"module_name": module_name, "module_grade_percentage": module_grade_percentage,
                               "module_credits": module_credits, "module_grade_point": module_grade_point,  
                               "module_letter_grade": module_letter_grade, "module_result": module_result}
                modules_list.append(module_info)

            else:
                print("Error: Invalid value(s) module not added")

        except ValueError:
            clear()
            print("Error: Expected integer value\n")

def update_module(modules_list):
    header = "=" * 106
    title = "Update module"
    heading = (
        f"   {header}\n"
        f"   |{title:^104}|\n"
        f"   {header}\n"
        f"   |{"Module Name":^32}"
        f"   |{"Module Credits":^32}"
        f"   |{"Module Grade Percentage":^32}|\n"
        f"   {header}\n"
    )

    clear()
    while True:
        module_index = -1

        print(heading)
        for module in modules_list:
            print(
                f"{module_index + 2}. "
                f"|{module["module_name"]:^35}"
                f"|{module["module_credits"]:^35}"
                f"|{module["module_grade_percentage"]:^32}|\n"
            )
            module_index += 1

        try: 
            response = int(input(f"Which module do you wish to update or enter '0' once complete: "))
            if response == 0:
                break

            if 0 <= (response -1) <= module_index and modules_list:
                updated_module_name = input("Enter new module name or press enter to unchanged: ")
                if updated_module_name != "":
                    modules_list[response -1]["module_name"] = updated_module_name                    
                
                update_module_credits = input("Enter new module credits or press enter to unchanged: ")
                if update_module_credits != "" and 1 <= int(update_module_credits) <= 4:
                    modules_list[response -1]["module_credits"] = int(update_module_credits)

                update_module_grade_percentage = input("Enter new module percentage or press enter to unchanged: ")
                if update_module_grade_percentage != "" and 0 <= int(update_module_grade_percentage) <= 100:
                    modules_list[response -1]["module_grade_percentage"] = int(update_module_grade_percentage)

                is_deferred = input(f"Was this module deferred i.e. coursework incomplete (y/n): ")
                if is_deferred == "y":
                    module_result = "deferred"
                elif is_deferred == "n":
                    module_result = get_pass_or_fail_result(modules_list[response -1]["module_grade_percentage"])
                

                clear()
                if is_deferred == "y" or is_deferred == "n":
                    modules_list[response -1]["module_result"] = module_result
                else:
                    print("Error: Invalid value given for whether module is deferred\n")
                    continue

                if not (1 <= int(update_module_credits) <= 4 and 0 <= int(update_module_grade_percentage) <= 100):
                    print("Error: Invalid value(s), left unchanged\n")
                    continue

                print(f"Updated: {modules_list[response -1]["module_name"]}"
                      f" with {modules_list[response -1]["module_credits"]}"
                      f" number of credits and {modules_list[response -1]["module_grade_percentage"]}%\n"
                )
            else:
                clear()
                print("Error: Integer entered is not a valid option\n") # Handle when input is integer but not valid

        except ValueError:
            clear()
            print("Error: Expected integer value\n") # Handle when input is not integer

def delete_module(modules_list):
    header = "=" * 106
    title = "Update module"
    heading = (
        f"   {header}\n"
        f"   |{title:^104}|\n"
        f"   {header}\n"
        f"   |{"Module Name":^32}"
        f"   |{"Module Credits":^32}"
        f"   |{"Module Grade Percentage":^32}|\n"
        f"   {header}\n"
    )

    clear()
    while True:
        module_index = -1

        print(heading)
        for module in modules_list:
            print(
                f"{module_index + 2}. "
                f"|{module["module_name"]:^35}"
                f"|{module["module_credits"]:^35}"
                f"|{module["module_grade_percentage"]:^32}|\n"
            )
            module_index += 1

        try: 
            response = int(input(f"Which module do you wish to update or enter '0' once complete: "))
            if response == 0:
                break

            if 0 <= (response -1) <= module_index and modules_list:

                confirmation = input(f"Type 'del' to confirm deletion: ")

                if confirmation == 'del':
                    deleted_module_name = modules_list[response -1]["module_name"]
                    deleted_module_credits = modules_list[response -1]["module_credits"]
                    deleted_module_grade_percentage = modules_list[response -1]["module_grade_percentage"]

                    del modules_list[response -1]

                    clear()
                    print(f"Deleted: {deleted_module_name}"
                        f" with {deleted_module_credits}"
                        f" number of credits and {deleted_module_grade_percentage}%\n"
                    )
                else:
                    clear()
            else:
                clear()
                print("Error: Integer entered is not a valid option\n") # Handle when input is integer but not valid

        except ValueError:
            clear()
            print("Error: Expected integer value\n") # Handle when input is not integer


def get_grade_point(percentage):
    if percentage >= 90:
        return 4.3
    elif percentage >= 80:
        return 4.0
    elif percentage >= 75:
        return 3.67
    elif percentage >= 70:
        return 3.33
    elif percentage >= 65:
        return 3.0
    elif percentage >= 60:
        return 2.67
    elif percentage >= 55:
        return 2.33
    elif percentage >= 50:
        return 2.0
    elif percentage >= 45:
        return 1.67
    elif percentage >= 40:
        return 1.3
    elif percentage >= 30:
        return 0.86
    else:
        return 0.0
    
def get_letter_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 75:
        return "A-"
    elif percentage >= 70:
        return "B+"
    elif percentage >= 65:
        return "B"
    elif percentage >= 60:
        return "B-"
    elif percentage >= 55:
        return "C+"
    elif percentage >= 50:
        return "C"
    elif percentage >= 45:
        return "D+"
    elif percentage >= 40:
        return "D"
    elif percentage >= 30:
        return "E"
    else:
        return "U"

def get_pass_or_fail_result(percentage):
    if percentage >= 90:
        return "pass"
    elif percentage >= 80:
        return "pass"
    elif percentage >= 75:
        return "pass"
    elif percentage >= 70:
        return "pass"
    elif percentage >= 65:
        return "pass"
    elif percentage >= 60:
        return "pass"
    elif percentage >= 55:
        return "pass"
    elif percentage >= 50:
        return "pass"
    elif percentage >= 45:
        return "fail"
    elif percentage >= 40:
        return "fail"
    elif percentage >= 30:
        return "fail"
    else:
        return "fail"
    

def password_manager(modules_list, student_info):
    try:
        with open("pswd.txt", "r") as file:
            content = file.read()
            file.close()

            if content == "":
                create_password()

                clear()
                print("Password created successfully")

                login_with_password(modules_list, student_info)
            else:
                clear()
                login_with_password(modules_list, student_info)
    except FileNotFoundError:
        with open("pswd.txt", "w") as file:
            file.close()
        create_password()


def create_password():
    clear()
    while True:
        first_password_entry = getpass.getpass(prompt="Enter a new password or enter 'exit' to exit program: ", echo_char='*')
        if first_password_entry == 'exit':
            print("Exiting...")
            sys.exit(0)
        
        confirmation_password_entry = getpass.getpass(prompt="\nConfirm a new password: ", echo_char='*')

        if first_password_entry == confirmation_password_entry:
            #encode password as base64
            password_bytes = first_password_entry.encode('utf-8')
            encoded_bytes = base64.b64encode(password_bytes)
            encoded_password = encoded_bytes.decode('utf-8')

            with open("pswd.txt", "w") as file:
                file.write(f"{encoded_password}")
                file.close()
            break
        else:
            clear()
            print("Error: Password don't match\n")

def login_with_password(modules_list, student_info):
    attempts = 3

    clear()
    while 1 <= attempts:
        password_attempt = getpass.getpass(prompt="Enter password or enter 'exit' to exit program: ", echo_char='*')
        if password_attempt == 'exit':
            print("Exiting...")
            sys.exit(0)
        
        password_attempt_bytes = password_attempt.encode('utf-8')
        encoded_bytes = base64.b64encode(password_attempt_bytes)
        encoded_password_attempt = encoded_bytes.decode('utf-8')

        with open("pswd.txt", "r") as file:
            encoded_password = file.read()
            if encoded_password_attempt == encoded_password:
                dashboard(modules_list, student_info)
                sys.exit(0)
            else:
                attempts -= 1
                clear()
                print(f"Incorrect password, you have {attempts} attempts left")
                continue
    print("Exiting...")
    
def dashboard(modules_list, student_info):
    num_of_equals = 103
    student_name = student_info["student_name"]
    student_programme = student_info["student_programme"]
    target_gpa = student_info["student_target_gpa"]
    credits_needed_to_graduate = student_info["student_required_num_of_credits"]

    options = [
        "1. Update student information",
        "2. Manage student modules",
        "3. View student report",
        "4. Exit"
    ]

    menu = (
        f"What would you like to do?\n"
        f"{'\n'.join(options)}\n\n"
        f"Enter response here: "
    )
    
    clear()
    while True:
        current_gpa = calculate_weighted_gpa(modules_list)
        credits_obtained = calculate_credits_obtained(modules_list)
        progress_percent = (credits_obtained * 100) // credits_needed_to_graduate
        progress_left = 100 - progress_percent
        
        print(f"{'=' * num_of_equals}\n"
            f"{"Dashboard":^103}\n"
            f"{'=' * num_of_equals}\n")

        # Calculate labels to ensure exact spacing
        line1_left = f"Student Name: {student_name}"
        line1_right = f"Student Programme: {student_programme}"
        # Use (num_of_equals - len(line1_left)) to justify the right side
        print(f"{line1_left}{line1_right:>{num_of_equals - len(line1_left)}}")

        line2_left = f"Current GPA: {current_gpa}"
        line2_right = f"Target GPA: {target_gpa}"
        print(f"{line2_left}{line2_right:>{num_of_equals - len(line2_left)}}")

        line3_left = f"Credits Obtained: {credits_obtained}"
        line3_right = f"Credits Needed to Graduate: {credits_needed_to_graduate}"
        print(f"{line3_left}{line3_right:>{num_of_equals - len(line3_left)}}")

        print(f"{"█" * progress_percent}{"-" * progress_left} {progress_percent}%\n"
                f"{'=' * num_of_equals}\n\n"
        )

        try:
            response = int(input(menu))
            
            if response == 1:
                student_info_management(student_info)
                clear()
            elif response == 2:
                module_management(modules_list)
                clear()
            elif response == 3:
                generate_report(modules_list, student_info)
                clear()
            elif response == 4:
                save_modules(modules_list)
                save_student(student_info)
                print("Exiting...")
                sys.exit(0)
            else:
                clear()
                print("Error: Invalid response\n")
        except ValueError:
            clear()
            print("Error: Invalid response\n")


def calculate_credits_obtained(modules_list):
    credits_obtained = 0
    for module in modules_list:
        if module["module_result"] == "pass":
            credits_obtained += module["module_credits"]
    return credits_obtained


# Revise this and implement save and load 
def calculate_weighted_gpa(modules_list):
    total_grade_points = 0.0
    total_credits = 0.0

    for module in modules_list:
        if module["module_result"] != "deferred":
            total_grade_points += float(module["module_grade_point"]) * float(module["module_credits"])
            total_credits += float(module["module_credits"])
    if total_credits > 0:
        return round(total_grade_points / total_credits, 2)
    else:
        return 0.0

def student_info_management(student_info):
    header = "=" * 24
    title = "Student Management"
    options = [
        "1. Student ID",
        "2. Student Name",
        "3. Programme",
        "4. Current Sem",
        "5. Required credits to graduate",
        "6. Target GPA",
        "7. Update all consecutively",
        "8. Return to Dashboard"
    ]

    menu = (
        f"{header}\n"
        f"{title}\n"
        f"{header}\n"
        f"What would you like to update?\n"
        f"{'\n'.join(options)}\n\n"
        f"Enter response here: "
    )

    clear()
    while True:
        try:
            
            response = int(input(menu))

            if response == 1:
                student_id = input("Enter the student's ID or press enter to leave unchanged: ")
                if student_id != "" and 1 <= int(student_id):
                    student_info = {"student_id":student_id}
                    clear()
                    print("Student ID was updated successfully.")
                else:
                    clear()
                    print("Student ID was left unchanged.")

            elif response == 2:
                student_name = input("Enter the student's name or press enter to leave unchanged: ")
                if student_name != "" and len(student_name) <= 20:
                    student_info = {"student_name": student_name}
                    clear()
                    print("Student name was updated successfully.")
                else:
                    clear()
                    print("Student name was left unchanged.")

            elif response == 3:
                student_programme = input("Enter the student's programme or press enter to leave unchanged: ")
                if student_programme != "" and len(student_programme) <= 200:
                    student_info = {"student_programme": student_programme}
                    clear()
                    print("Student programme was updated successfully.")
                else:
                    clear()
                    print("Student programme was left unchanged.")

            elif response == 4:
                student_current_semester = input("Enter the student's name or press enter to leave unchanged: ")
                if student_current_semester != "" and len(student_current_semester) <= 50:
                    student_info = {"student_current_semester": student_current_semester}
                    clear()
                    print("Student current semester was updated successfully.")
                else:
                    clear()
                    print("Student current semester was left unchanged.")

            elif response == 5:
                student_required_num_of_credits = input("Enter the number of credits the student needs to graduate or press enter to leave unchanged: ")
                if student_required_num_of_credits != "" and 1 <= int(student_required_num_of_credits) < 200:
                    student_info = {"student_required_num_of_credits": student_required_num_of_credits}
                    clear()
                    print("Student 'credits needed to graduate' was updated successfully.")
                else:
                    clear()
                    print("Student 'credits needed to graduate' was left unchanged.")

            elif response == 6:
                student_target_gpa = input("Enter the student's target GPA or press enter to leave unchanged: ")
                if student_target_gpa != "" and 0.0 < float(student_target_gpa) <= 4.3:
                    student_info = {"student_target_gpa": student_target_gpa}
                    clear()
                    print("Student target gpa was updated successfully.")
                else:
                    clear()
                    print("Student target gpa was left unchanged.")

            elif response == 7:
                update_student_info_consecutively(student_info)

            elif response == 8:
                return
            
            else:
                print("Error: Invalid response\n") # handles when input is integer but not valid
                
        except ValueError:
            clear()
            print("Error: Invalid response\n") # handles when input is not integer

def update_student_info_consecutively(student_info):
    which_variable_has_invalid_data_type = ""

    clear()
    while True:

        try:
            student_id = input("Enter the student's ID or press enter to leave unchanged: ")
            which_variable_has_invalid_data_type = "Student ID"
            if student_id != "" and 1 <= int(student_id):
                student_info = {"student_id":student_id} 
            else:
                print("Error: invalid data response for student ID.\n"
                      "Student ID was left unchanged\n")

            student_name = input("Enter the student's name or press enter to leave unchanged: ")
            if student_name != "" and len(student_name) <= 20:
                student_info = {"student_name": student_name}
            else:
                print("Error: invalid data response for student name\n"
                      "Student name was left unchanged\n")

            student_programme = input("Enter the student's programme or press enter to leave unchanged: ")
            if student_programme != "" and len(student_programme) <= 200:
                student_info = {"student_programme": student_programme}
            else:
                print("Error: invalid data response for student programe\n"
                      "Student programme was left unchanged\n")

            student_current_semester = input("Enter the student's current semester or press enter to leave unchanged: ")
            if student_current_semester != "" and len(student_current_semester) <= 50:
                student_info = {"student_current_semester": student_current_semester}
            else:
                print("Error: invalid data response for student current semester\n"
                      "Student current semester was left unchanged\n")

            student_required_num_of_credits = input("Enter the number of credits the student needs to graduate or press enter to leave unchanged: ")
            which_variable_has_invalid_data_type = "Student Required number of credits to graduate"
            if student_required_num_of_credits != "" and 1 <= int(student_required_num_of_credits) < 200:
                student_info = {"student_required_num_of_credits": student_required_num_of_credits}
            else:
                print("Error: invalid data response for student number of credits needed to graduate\n"
                      "Student number of credits needed to graduate was left unchanged\n")

            student_target_gpa = input("Enter the student's target GPA or press enter to leave unchanged: ")                
            which_variable_has_invalid_data_type = "Student target gpa"
            if student_target_gpa != "" and 0.0 < float(student_target_gpa) <= 4.3:
                student_info = {"student_target_gpa": student_target_gpa}
            else:
                print("Error: invalid data response for student target gpa\n"
                      "Student target gpa was left unchanged\n")

            clear()
            print("Student Information was updated successfully.")
            break

        except ValueError:
            clear()
            print(f"Error: Invalid data for {which_variable_has_invalid_data_type}\n")

def generate_report(modules_list, student_info):
    gpa = calculate_weighted_gpa(modules_list)
    num_of_equals = 100
    clear()
    print(f"{'='*num_of_equals}\n"
          f"STUDENT REPORT: {student_info['student_name']}\n"
          f"{'='*num_of_equals}")
    
    print(f"{"Module Name":<20} | "
          f"{"Module Letter Grade":<19} | "
          f"{"Module Credits":<19} | "
          f"{"Module Result":<13}\n"
          f"{'-'*num_of_equals}")

    for module in modules_list:
        print(f"{module['module_name']:<20} | "
              f"{module['module_letter_grade']:<19} | "
              f"{module['module_credits']:<19} | "
              f"{module['module_result']:<13}")
    print(f"{'-'*num_of_equals}\n"
          f"Weighted GPA: {gpa:.2f}\n"
          f"{'='*num_of_equals}\n")
    input("Press enter to return to dashboard...")


def main():
    modules_list = load_modules()
    student_info  = load_student()

    # ── Defaults (used only when no CSV files exist yet) ──────────────────
    if not modules_list:
        modules_list = [
        {
        "module_name": "Data Structures",
        "module_grade_percentage": 85,
        "module_credits": 4,
        "module_grade_point": 4.0,
        "module_letter_grade": "A",
        "module_result": "pass"
    },
    {
        "module_name": "Web Development",
        "module_grade_percentage": 72,
        "module_credits": 3,
        "module_grade_point": 3.33,
        "module_letter_grade": "B+",
        "module_result": "pass"
    },
    {
        "module_name": "Discrete Math",
        "module_grade_percentage": 35,
        "module_credits": 4,
        "module_grade_point": 0.86,
        "module_letter_grade": "E",
        "module_result": "fail"
    },
    {
        "module_name": "Ethics in Tech",
        "module_grade_percentage": 0,
        "module_credits": 2,
        "module_grade_point": 0.0,
        "module_letter_grade": "U",
        "module_result": "deferred"
    }
    ]

    if not student_info:
        student_info = {
            "student_id": "0000001",
            "student_name": "Mary P Jane",
            "student_programme": "Computer Network and Security",
            "student_current_semester": "Semester 2",
            "student_required_num_of_credits": 120,
            "student_target_gpa": 3.5
        }

    password_manager(modules_list, student_info)

if __name__ == "__main__":
    main()