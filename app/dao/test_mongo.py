

def test_mongo_all(client):
    dbs = client.list_databases()
    for c in dbs:
        print(c)

    dbs = client.list_database_names()
    for c in dbs:
        print(c)

    database = client.get_database("sample_mflix")
    collection_list = database.list_collections()
    for c in collection_list:
        print(c)

    collection_list = database.list_collection_names()
    for c in collection_list:
        print(c)

    return {}

    #movies = database.get_collection("movies")

def mongo_collection_delete(database):
    collection = database["test_collection"]
    collection.drop()
    # client.drop_database("test_database")

def mongo_add(collection):
    new_show = {
        "title": "Back to the Future",
        "name": "FRIENDS",
        "year": 1994
    }
    id = collection.insert_one(new_show).inserted_id

def mongo_find(collection):
    query = {"title": "Back to the Future"}
    movie = collection.find_one(query)
    print(movie)