from pymongo import MongoClient

uri = "mongodb://localhost:27017/"
client = MongoClient(uri)

try:
    client.admin.command("ping")
    print("Connected successfully")
    
    for i in client.list_database_names():
        print(i)
        
    client.close()

except Exception as e:
    raise Exception("The following error occurred: ", e)



# User profile
## User preferences

# location
# profession
# industry
# interests
# news_source
# news_topics

## User login - O2 auth

# username
# password