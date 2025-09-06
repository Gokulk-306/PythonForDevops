import os

def list_files(folder):
    try:
        files = os.listdir(folder)
        return files, None
    except FileNotFoundError:
        return None, "Folder not found"
    except PermissionError:
        return None, "Permission denied"

def main():
    folders = input("Enter the folders separated by space: ").split()

    for folder in folders:
        files, errors = list_files(folder)

        if files:
            i = 1
            print(f"-- List in {folder} --")
            for file in files:
                print(i,":",file)
                i += 1
        else:
            print(f"Error in {folder}: {errors}")
if __name__ == "__main__":
    main()

