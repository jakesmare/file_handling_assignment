# assignment.py

def read_and_write_file():
    try:
        input_filename = input("Enter the filename to read: ")

        with open(input_filename, "r") as infile:
            content = infile.read()

        modified_content = content.upper()

        output_filename = "modified_" + input_filename
        with open(output_filename, "w") as outfile:
            outfile.write(modified_content)

        print(f"✅ Successfully read from {input_filename} and wrote to {output_filename}")

    except FileNotFoundError:
        print("❌ Error: The file you entered does not exist.")
    except PermissionError:
        print("❌ Error: You don’t have permission to read this file.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")


if __name__ == "__main__":
    read_and_write_file()
