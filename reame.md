# LAB 02: EXCEPTION HANDLING AND FILE HANDLING IN PYTHON

## 1. Objectives

- To understand different types of errors and exceptions in Python.
- To learn how to handle exceptions using `try`, `except`, `else`, and `finally`.
- To understand file handling operations in Python.
- To learn how to create, write, and read text files.
- To understand the use of functions in file handling.
- To learn how to repeat and store text in a file.

## 2. Theory

### A. Exception Handling

Exception handling is a method of handling errors that occur during the execution of a program. It prevents the program from stopping suddenly and allows it to display meaningful error messages.

Python provides the following keywords for exception handling:

- **try:** Contains the code that may generate an error.
- **except:** Handles the error if it occurs.
- **else:** Executes when no exception occurs.
- **finally:** Executes whether an exception occurs or not.

Some common exceptions in Python are:

- `ZeroDivisionError`: Occurs when a number is divided by zero.
- `ValueError`: Occurs when an invalid value is provided.
- `FileNotFoundError`: Occurs when the specified file does not exist.

### B. File Handling

File handling is used to create, read, and write data in files. Python provides the `open()` function to perform file operations.

Common file modes are:

- `r`: Opens a file for reading.
- `w`: Opens a file for writing. It creates a new file or overwrites existing content.
- `a`: Opens a file for adding new content.

The `with open()` statement is used to handle files safely because it automatically closes the file after the operation is completed.

### C. Functions

Functions are reusable blocks of code that perform specific tasks. In this lab, functions are used to write notes, read notes, and repeat notes in text files.

## 3. Programs and Outputs

### Program 1: Division by Zero

**Code:**

```python
division = 5/0
print(division)
```

**Output:**

```text
ZeroDivisionError: division by zero
```

### Program 2: Exception Handling

**Code:**

```python
try:
    a = int(input("enter numerator"))
    b = int(input("enter denominator"))
    division = a/b

except ZeroDivisionError:
    print("cant divide by zero")

except ValueError:
    print("please enter a valid number")

except Exception as e:
    print("Unexpected Error: {e}")

else:
    print(division)

finally:
    print("program has ended")
```

**Output (when denominator is zero):**

```text
enter numerator 10
enter denominator 0
cant divide by zero
program has ended
```

### Program 3: Writing, Reading and Repeating Notes

**Code:**

```python
def write_notes():
    note = input("enter a note:")
    with open("notes.txt", "w") as f:
        f.write(note)
    print("note saved")

def read_notes():
    try:
        filename = input("enter the name of file:")
        with open(filename, "r") as file:
            data = file.read()
            print("your note is", data)

    except FileNotFoundError:
        print("enter a valid filename")

    finally:
        print("program has ended")

def repeat_note():
    note = input("type a note:")
    try:
        times = int(input("enter the number of repeatations of note:"))
        with open("repeated_notes.txt", "w") as f:
            for _ in range(times):
                f.write(note + "\n")
        print("saved to repeated_notes.txt")

    except ValueError:
        print("enter a valid number")

write_notes()
read_notes()
repeat_note()
```

**Output (sample):**

```text
enter a note: i am a student of cosmos
note saved
enter the name of file: notes.txt
your note is i am a student of cosmos
program has ended
```

### Program 4: Writing Data into a File

**Code:**

```python
with open("prakriti.txt", "w") as f:
    f.write("this is text ")
    f.write("this is text2")
```

**Output:**

The following content is stored in `prakriti.txt`:

```text
this is text this is text2
```

### Program 5: Reading Data from a File

**Code:**

```python
with open("prakriti.txt", "r") as f:
    data = f.read()

print(data)
```

**Output:**

```text
this is text this is text2
```

### Program 6: Repeating Notes in a File

The program stores the entered note multiple times in `repeated_notes.txt`.

**Sample file content:**

```text
i love python
i love python
i love python
i love python
i love python
```

## 4. Discussion

In this lab, different Python programs were performed to understand exception handling and file handling.

The first program demonstrated how a division-by-zero error occurs. The second program showed how exceptions can be handled using `try`, `except`, `else`, and `finally` blocks.

The file handling programs demonstrated how to create text files, write information into them, read stored data, and repeat notes multiple times. Functions were also used to make the programs organized and reusable.

These practical exercises helped in understanding how Python manages errors and performs file operations.

## 5. Conclusion

From this lab, I learned how to handle different types of exceptions in Python and how to work with text files. I also understood the use of functions, file opening modes, and different exception handling blocks.

Overall, this lab improved my understanding of Python error handling and file management operations.