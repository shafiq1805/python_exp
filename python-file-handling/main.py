# =========================
# PYTHON FILE HANDLING DEMO
# =========================

# STEP 1 — CREATE + WRITE FILE

with open("student.txt", "w") as file:
    file.write("Name: Shafiq\n")
    file.write("Course: Python\n")
    file.write("City: Chennai\n")

print("File created and data written successfully")


# STEP 2 — READ FILE

print("\nReading File Content:\n")

with open("student.txt", "r") as file:
    content = file.read()
    print(content)


# STEP 3 — APPEND NEW DATA

with open("student.txt", "a") as file:
    file.write("Status: Learning AI\n")

print("\nNew data appended successfully")


# STEP 4 — READ AGAIN

print("\nUpdated File Content:\n")

with open("student.txt", "r") as file:
    updated_content = file.read()
    print(updated_content)