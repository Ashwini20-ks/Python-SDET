logs = [{"api": "login" , "time" :2.5},
        {"api": "payment" , "time" :1.2}
        {"api": "search" , "time" :3.1}]
sorted_data = sorted(
                    logs,
                    key =lambda x : x['time']

)