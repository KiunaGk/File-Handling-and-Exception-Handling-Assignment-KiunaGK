# file_read_write.py
# 🖋️ File Read & Write Challenge
# This program reads a file and writes a modified version into a new file.

def modify_content(text):
    """
    Modify the content of the file.
    For this example, we’ll convert text to uppercase.
    You can replace this with any custom modification.
    """
    return text.upper()

def main():
    # Input and output file names
    input_file = "input.txt"
    output_file = "output.txt"

    try:
        # Open and read the input file
        with open(input_file, "r") as f:
            content = f.read()

        # Modify the content
        modified_content = modify_content(content)

        # Write to a new output file
        with open(output_file, "w") as f:
            f.write(modified_content)

        print(f"✅ Modified content written to '{output_file}'")

    except FileNotFoundError:
        print(f"❌ Error: '{input_file}' does not exist.")
    except Exception as e:
        print(f"⚠️ An error occurred: {e}")

if __name__ == "__main__":
    main()
