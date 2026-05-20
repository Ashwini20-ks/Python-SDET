users = [
    {"name" : "john" , "active" :True},
    {"name" : "sam" , "active" :False},
    {"name" : "Alice" , "active" :True},
    {"name" : "jarad" , "active" :False},
]

active_users = [
    user["name"] for user in users if user["active"]
]
print(active_users)