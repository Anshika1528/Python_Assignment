files = ["file1.txt", "file2.txt", "file3.txt"]

unique = set()

with open("merged.txt", "w") as outfile:

    for file in files:

        with open(file, "r") as infile:

            for line in infile:
                if line not in unique:
                    unique.add(line)
                    outfile.write(line)

print("Files merged successfully")