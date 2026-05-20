
import logging

with open ("assessment.log","r") as file:
    for line in file:
        if "INFO" in line:
            print("INFO Found:")
            print(line.strip())
            print("=============================")