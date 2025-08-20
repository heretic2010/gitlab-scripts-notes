import requests


GITLAB_URL = "http://192.168.88.235:8080"  
PRIVATE_TOKEN = ""     
DEFAULT_VISIBILITY = "public"            


GROUPS_STRUCTURE = {
    "parent_group": {
        "name": "main-group",
        "path": "main-group-1",
        "description": "glavnaia gruppa-1",
        "subgroups": {
            "subgroup1": {
                "name": "subgroup-1",
                "path": "subgroup-1",
                "description": "Первая подгруппа",
                "subgroups": {}  
            },
            "subgroup2": {
                "name": "subgroup-2",
                "path": "subgroup-2-2",
                "description": "Вторая подгруппа",
                "subgroups": {
                    "nested_subgroup": {
                        "name": "Вложенная подгруппа",
                        "path": "nested-subgroup",
                        "description": "Подгруппа внутри подгруппы 2"
                    }
                }
            }
        }
    },
    "another_parent_group": {
        "name": "another-main-group",
        "path": "another-main-group-2",
        "description": "Еще одна родительская группа"
    }
}

def create_gitlab_group(parent_id, group_config):
    """
    Создает группу в GitLab
    """
    headers = {
        "Private-Token": PRIVATE_TOKEN,
        "Content-Type": "application/json"
    }
    
    data = {
        "name": group_config["name"],
        "path": group_config["path"],
        "description": group_config.get("description", ""),
        "visibility": group_config.get("visibility", DEFAULT_VISIBILITY)
    }
    
    if parent_id:
        data["parent_id"] = parent_id
    
    response = requests.post(f"{GITLAB_URL}/api/v4/groups", headers=headers, json=data)
    
    if response.status_code == 201:
        print(f"Группа '{group_config['name']}' успешно создана!")
        return response.json()["id"]
    else:
        print(f"Ошибка при создании группы '{group_config['name']}': {response.status_code} - {response.text}")
        return None

def create_groups_structure(parent_id=None, groups_structure=None):
    """
    Рекурсивно создает структуру групп и подгрупп
    """
    for group_key, group_config in groups_structure.items():
       
        current_group_id = create_gitlab_group(parent_id, group_config)
        
        if current_group_id and "subgroups" in group_config and group_config["subgroups"]:
            
            create_groups_structure(current_group_id, group_config["subgroups"])

def main():
    print("Начало создания структуры групп в GitLab...")
    create_groups_structure(groups_structure=GROUPS_STRUCTURE)
    print("Процесс завершен.")

if __name__ == "__main__":
    main()