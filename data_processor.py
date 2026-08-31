def process_user_data(user_record):
    if 'id' not in user_record or not isinstance(user_record['id'], int):
        return 'Error: Invalid ID'
    if 'name' not in user_record or len(user_record['name']) == 0:
        return 'Error: Missing name'
    user_record['name'] = user_record['name'].strip().title()
    return f"User {user_record['id']}: {user_record['name']}"
