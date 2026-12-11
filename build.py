# This script removes unnecessary brackets in the program.src for tests.

def main():
    with open("build/tests.src", "r") as f:
        program_src = f.read()
        program_src = program_src.replace("TEST(", "TEST").replace("end function)", "end function")

    with open("build/tests.src", "w") as f:
        f.write(program_src)

if __name__ == '__main__':
    main()