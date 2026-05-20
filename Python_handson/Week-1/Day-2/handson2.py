test_cases =[
    ["Login test" , "Enabled"],
    ["Payment test" , "Enabled"],
    ["camera validation" , "Disabled"],
    ["GPU stress test" , "Enabled"],
    ["critical" , "Failed"],
    ["Bluetooth" , "Enabled"]
]
print("====== AUTOMATION EXECUTION STARTED =====")

for test in test_cases:

    test_name =test[0]
    status =test[1]
    
    #skip disabled tests
    if status == "Disabled":
        print("\n skipping:" ,test_name)
        continue

    #stop execution on critical failure 
    if status == "Failed":
        print("\n CRITICAL FAILURE FOUND")
        print(" Stopping Execution:" ,test_name)
        break

    print("\n Executing:" , test_name)
    print("Execution Successful")


print("\n======EXECUTION FINISHED =====")
