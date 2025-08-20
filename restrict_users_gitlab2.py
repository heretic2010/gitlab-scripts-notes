import requests
import json
from typing import List, Dict
from urllib3.exceptions import InsecureRequestWarning
from datetime import datetime

requests.packages.urllib3.disable_warnings(category=InsecureRequestWarning)

GITLAB_URL = "http://192.168.88.235:8080"  
PRIVATE_TOKEN = ""  
OUTPUT_FILE = f"gitlab_users_{datetime.now().strftime('%d.%m.%Y_%H.%M.%S')}.json" 
PER_PAGE = 100  
MAX_USERS_TO_PROCESS = 1000 

USER_RESTRICTIONS = {
    "can_create_group": True,
    "projects_limit": 1000
}

def get_users() -> List[Dict]:
    """Получает список пользователей, исключая root"""
    headers = {
        "Private-Token": PRIVATE_TOKEN
    }
    
    params = {
        "per_page": PER_PAGE,
        "active": True,
        "humans": True
    }
    
    users = []
    page = 1
    
    while True:
        params["page"] = page
        response = requests.get(
            f"{GITLAB_URL}/api/v4/users",
            headers=headers,
            params=params,
            verify=False
        )
        
        if response.status_code != 200:
            print(f"Ошибка при получении пользователей: {response.status_code} - {response.text}")
            break
            
        page_users = response.json()
        if not page_users:
            break
            
        filtered_users = [
            {"id": user["id"], "username": user["username"]}
            for user in page_users
            if user["username"] != "root"
        ]
        
        users.extend(filtered_users)
        page += 1
    
    return users

def apply_user_restrictions(user_id: int) -> bool:
    """Применяет ограничения к пользователю"""
    headers = {
        "Private-Token": PRIVATE_TOKEN,
        "Content-Type": "application/json"
    }
    
    response = requests.put(
        f"{GITLAB_URL}/api/v4/users/{user_id}",
        headers=headers,
        json=USER_RESTRICTIONS,
        verify=False
    )
    
    if response.status_code == 200:
        print(f"Ограничения успешно применены для пользователя ID {user_id}")
        return True
    else:
        print(f"Ошибка при применении ограничений для пользователя ID {user_id}: {response.status_code} - {response.text}")
        return False

def save_to_file(users: List[Dict], filename: str) -> None:
    """Сохраняет данные в JSON файл"""
    with open(filename, 'w') as f:
        json.dump(users, f, indent=2)
    print(f"Данные сохранены в файл: {filename}")

def main():
    print("Получение списка пользователей из GitLab...")
    users = get_users()
    
    if not users:
        print("Не удалось получить пользователей или список пуст")
        return
    
    print(f"Найдено {len(users)} пользователей (исключая root)")
    
    save_to_file(users, OUTPUT_FILE)
    
    print("\nПрименение ограничений для пользователей (максимум {MAX_USERS_TO_PROCESS}):")
    
    
    users_to_process = users[:MAX_USERS_TO_PROCESS]
    
    for user in users_to_process:
        apply_user_restrictions(user["id"])
    
    print(f"\nОбработка завершена. Ограничения применены к {len(users_to_process)} пользователям.")

if __name__ == "__main__":
    main()