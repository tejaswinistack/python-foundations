# Excercise 1 | pathlib, relative path, absolute path

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
data_dir=BASE_DIR/"data"
sample_file=data_dir/"sample.txt"
output_file=data_dir/"output.txt"

print("sample file path:", sample_file)
print("data directoty path:", data_dir)
print("sample file name:",sample_file.name, "and type:", sample_file.suffix, " parent directory:",sample_file.parent)
print("file absolute path:", sample_file.absolute())
print("is it a file:",sample_file.is_file())
print("file exista:",sample_file.exists())

missing_file=data_dir/"missing.txt"

print("check if missing file exists:",missing_file.exists())

# read complete file content with explicit open and close  
def read_entire_file(filepath):
    file=open(filepath,"r")

    file_content=file.read()
    print("Complete file content:\n",file_content)

    file.close()

#read complete file content using with(context manager)
def read_entire_file_using_with(filepath):
    with open(filepath, "r") as file:
        file_content=file.read()
        print("Complete file content:\n",file_content)
    print("Is file closed:", file.closed)

# read file one line at a time
def read_file_line_by_line(filepath):
    with open(filepath,"r") as file:
        file_content="file content by line:"
        while(file_content!=""):
            file_content=file.readline()
            if file_content != "":
                print(file_content)
    
# read all lines of file at a time into a list
def read_all_lines(filepath):
    with open(filepath,"r") as file:
        file_content=file.readlines()
        print("read all lines at a time :",file_content)
        print("total lines read:",len(file_content))

# read file using direct iteration
def iterate_file_lines(filepath):
    with open(filepath,"r") as file:
        for i, line in enumerate(file, start=1):
            print(f"Line {i}: {line}", end="")

# write to file
def write_to_file(output_file):
    with open(output_file,"w") as file:
        out_resp=file.write("Python file write\nline2 of file write\n")
        print("file write response:",out_resp)

    with open(output_file,"r") as file:
        print("reading the new file content:",file.read())

#append to file
def append_to_file(output_file):
    with open(output_file,"a") as file:
        file.write("new file data appended")

    with open(output_file,"r") as file:
        print("file content post append",file.read())
        

def main():
    read_entire_file(sample_file)
    read_entire_file_using_with(sample_file)
    read_file_line_by_line(sample_file)
    read_all_lines(sample_file)
    iterate_file_lines(sample_file)
    write_to_file(output_file=output_file)
    append_to_file(output_file=output_file)

main()

