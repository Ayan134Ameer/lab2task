# config = (
#     "MyApplication",
#     "1.0",
#     ("Windows", "Linux", "Mac"),
#     ("localhost", 3306, "mydatabase")
# )

# print("Application:", config[0])
# print("Version:", config[1])
# print("Environments:", config[2])
# print("Database:", config[3])


# config[1] = "2.0" Error as tuple is immutable so we use list

config = ["MyApplication", "1.0", ["Windows", "Linux"], ["localhost", 3306]]

config[1] = "2.0"

print(config)