# data transformer / serializer

# def individual_data(todo):
#     return{
#         "id":str(todo["_id"]),
#         "title":todo["title"],
#         "description":todo["description"],
#         "status":todo["is_completed"]
#     }

# def all_tasks(todos):
#     return[individual_data(todo) for todo in todos]


def individual_data(todo):
    return {
        "id": str(todo.get("_id")),
        "title": todo.get("title", ""),
        "description": todo.get("description", ""),
        "is_completed": todo.get("is_completed", False),
        "is_deleted": todo.get("is_deleted", False),
        "updated_at": todo.get("updated_at"),
        "creation": todo.get("creation"),
    }

def all_tasks(todos):
    return [individual_data(todo) for todo in todos]

