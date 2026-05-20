
import logging
with open("test.log","r") as file:
    for line in file:
        if "INFO" in line:
            print("Failure LOg Found:")
            print(line.strip())
            print("======================")