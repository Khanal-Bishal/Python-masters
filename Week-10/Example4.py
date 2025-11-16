'''
Exercise 4 (Most Difficult): Nested Structure + Updates + Deduplication
Question:
Create the following nested structure:
    info = {
        "user": {
            "name": "Tom",
            "age": 18,
            "tags": ["python", "coding", "coding", "student"]
        },
        "scores": (85, 92, 88, 92),
        "extra": {"city": "Shanghai", "hobby": "music"}
    }

Perform the following operations:
1 Convert the tags list into a set (to remove duplicates), then convert it back into a list
2 Add a new key "level" with value "senior" into info
3 Convert the tuple "scores" into a list, then:
    Append a new score 90
    Calculate the average score (keep 2 decimal places)
4 Loop through dictionary info and print all keys and values
5 Summarize: In this exercise, which data types are mutable and which are immutable?
'''

info = {
    "user": {
        "name": "Tom",
        "age": 18,
        "tags": ["python", "coding", "coding", "student"]
    },
    "scores": (85, 92, 88, 92),
    "extra": {"city": "Shanghai", "hobby": "music"}
}
info["user"]["tags"] = set(info["user"]["tags"])
info["user"]["tags"] = list(info["user"]["tags"])
info["level"] = "senior"
info["scores"] = list(info["scores"])
info["scores"].append(90)
avg = round(sum(info["scores"])/len(info["scores"]), 2)
avg = f"{avg:.2f}"

for key, value in info.items():
    print(key, value)

# In this execrise all tuple and  string are immutable
