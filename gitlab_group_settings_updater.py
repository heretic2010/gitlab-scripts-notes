import requests
import json

# Конфигурация
GITLAB_URL = "http://192.168.88.235:8080"
PRIVATE_TOKEN = ""
HEADERS = {
    "PRIVATE-TOKEN": PRIVATE_TOKEN,
    "Content-Type": "application/json"
}

def get_all_groups():
    """Получить все группы и подгруппы GitLab"""
    groups = []
    page = 1
    while True:
        url = f"{GITLAB_URL}/api/v4/groups?per_page=100&page={page}"
        response = requests.get(url, headers=HEADERS)
        if response.status_code != 200:
            print(f"Ошибка при получении групп: {response.status_code}")
            break
        
        current_groups = response.json()
        if not current_groups:
            break
            
        groups.extend(current_groups)
        page += 1
    
    return groups

def update_group_settings(group_id):
    """Обновить настройки группы"""
    
    data = {"subgroup_creation_level": "owner"}
    url = f"{GITLAB_URL}/api/v4/groups/{group_id}"
    response = requests.put(url, headers=HEADERS, data=json.dumps(data))
    print(f"Группа {group_id}: subgroup_creation_level = owner - статус {response.status_code}")
    
    
    data = {"project_creation_level": "owner"}
    response = requests.put(url, headers=HEADERS, data=json.dumps(data))
    print(f"Группа {group_id}: project_creation_level = owner - статус {response.status_code}")

def main():
    
    groups = get_all_groups()
    if not groups:
        print("Не удалось получить группы или список групп пуст")
        return
    
    print(f"Найдено {len(groups)} групп")
    
    
    for group in groups:
        group_id = group['id']
        group_name = group['full_path']
        print(f"Обработка группы {group_id} ({group_name})")
        update_group_settings(group_id)

if __name__ == "__main__":
    main()