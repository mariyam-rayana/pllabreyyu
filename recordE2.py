input_filename = "input.txt"
output_filename = "output.txt"
with open(input_filename,'r') as input_file:
    lines = input_file.readlines()
with open(output_filename,'w') as output_file:
    for index, line in enumerate(lines,start=1):
        if index%2 != 0:
            output_file.write(line)