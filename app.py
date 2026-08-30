import sys
import os
import re


VALID_TYPES = ["error", "warning", "info", "debug"]


def parse_log_file(file_path, number_of_lines=10, log_types="error"):

    # Check file path
    if not os.path.isfile(file_path):
        raise Exception("Invalid file path: " + file_path)

    # Convert comma-separated types into list
    types = [x.strip().lower() for x in log_types.split(",")]

    # Validate log types
    for log_type in types:
        if log_type not in VALID_TYPES:
            raise Exception("Invalid log type: " + log_type)

    if number_of_lines <= 0:
        raise Exception("Number of lines must be greater than 0")

    # Read file
    with open(file_path, "r") as file:
        lines = file.readlines()

    result = []

    # Start from the end of file
    for line in reversed(lines):

        line = line.strip()

        if not line:
            continue

        # Get log type from [INFO], [ERROR], etc.
        match = re.match(r"\[(ERROR|WARNING|INFO|DEBUG)\]", line, re.IGNORECASE)

        if match:
            log_type = match.group(1).lower()

            if log_type in types:
                result.append(line)

        # Stop after required number of matching logs
        if len(result) == number_of_lines:
            break

    # Display logs in original order
    for line in reversed(result):
        print(line)


def main():

    if len(sys.argv) < 2:
        print("Usage:")
        print("python app.py <file_path> [number_of_lines] [log_types]")
        return

    # File path
    file_path = sys.argv[1]

    # Default number = 10
    number_of_lines = 10

    if len(sys.argv) >= 3:
        number_of_lines = int(sys.argv[2])

    # Default type = error
    log_types = "error"

    if len(sys.argv) >= 4:
        log_types = sys.argv[3]

    parse_log_file(
        file_path,
        number_of_lines,
        log_types
    )


if __name__ == "__main__":
    main()