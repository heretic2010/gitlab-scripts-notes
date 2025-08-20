import requests
from typing import List, Dict
from urllib3.exceptions import InsecureRequestWarning


requests.packages.urllib3.disable_warnings(category=InsecureRequestWarning)

def get_all_gitlab_users(gitlab_url: str, access_token: str, per_page: int = 100) -> List[Dict]:
    """
    Получает всех пользователей GitLab через API
    
    :param gitlab_url: URL GitLab (например, "http://192.168.88.235:8080")
    :param access_token: Personal Access Token с правами чтения пользователей
    :param per_page: Количество пользователей на странице (макс. 100)
    :return: Список словарей с информацией о пользователях
    """
    users = []
    page = 1
    has_more = True
    
    while has_more:
        try:
            response = requests.get(
                f"{gitlab_url}/api/v4/users",
                headers={"PRIVATE-TOKEN": access_token},
                params={
                    "page": page,
                    "per_page": per_page,
                    "active": True,
                    "humans": True
                },
                verify=False  
            )
            
            
            response.raise_for_status()
            
            page_users = response.json()
            if not page_users:
                break
                
            users.extend(page_users)
            
            
            next_page = response.headers.get('X-Next-Page', '')
            if next_page.isdigit():
                page = int(next_page)
            else:
                has_more = False
                
        except requests.exceptions.RequestException as e:
            print(f"Ошибка при получении страницы {page}: {str(e)}")
            break
    
    return users

def print_users_info(users: List[Dict]) -> None:
    """Печатает информацию о пользователях в читаемом формате"""
    print("\nСписок пользователей GitLab:")
    print("-" * 60)
    for user in users:
        print(f"ID: {user.get('id', 'N/A')}")
        print(f"Имя: {user.get('name', 'N/A')}")
        print(f"Логин: {user.get('username', 'N/A')}")
        print(f"Email: {user.get('email', 'N/A')}")
        print(f"Статус: {'Активен' if user.get('state', '') == 'active' else 'Неактивен'}")
        print(f"Дата создания: {user.get('created_at', 'N/A')}")
        print("-" * 60)

def main():
    
    config = {
        "gitlab_url": "http://192.168.88.235:8080", 
        "access_token": "",     
        "per_page": 100                               
    }
    
    config["gitlab_url"] = config["gitlab_url"].rstrip('/')
    
    print(f"Подключаемся к GitLab по адресу: {config['gitlab_url']}")
    print("Начинаем получение пользователей...")
    
    users = get_all_gitlab_users(
        gitlab_url=config["gitlab_url"],
        access_token=config["access_token"],
        per_page=config["per_page"]
    )
      
    print(f"\nВсего получено пользователей: {len(users)}")
    
    if users:
        print_users_info(users)
    else:
        print("Не удалось получить пользователей. Проверьте:")
        print("1. Доступность GitLab по указанному адресу")
        print("2. Корректность Access Token")
        print("3. Права доступа для используемого токена")

if __name__ == "__main__":
    main()