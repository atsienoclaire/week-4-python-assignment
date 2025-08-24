# File Read & Write Challenge

def process_file(input_file, output_file):
    try:
        # Open and read the input file
        with open(input_file, "r") as f:
            content = f.read()

        # Modify content: convert to uppercase
        modified_content = content.upper()

        # Write modified content to output file
        with open(output_file, "w") as f:
            f.write("=== MODIFIED FILE CONTENT ===\n")
            f.write(modified_content)

        print(f"Success ✅: Modified content written to '{output_file}'")

    except FileNotFoundError:
        print(f"Error ❌: File '{input_file}' not found.")
    except Exception as e:
        print(f"Unexpected error ❌: {e}")


# Example usage
process_file("input.txt", "output.txt")

# Error Handling Lab

def read_file_with_error_handling():
    filename = input("Enter the filename to read: ")

    try:
        with open(filename, "r") as f:
            content = f.read()
            print("\nFile Content:\n")
            print(content)
    except FileNotFoundError:
        print(f"Error ❌: The file '{filename}' does not exist.")
    except PermissionError:
        print(f"Error ❌: You don't have permission to read '{filename}'.")
    except Exception as e:
        print(f"Unexpected error ❌: {e}")


# Example usage
read_file_with_error_handling()

