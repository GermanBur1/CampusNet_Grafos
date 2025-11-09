from typing import List, Tuple, Optional
from model.graph import Vertex, Graph

def display_message(message: str):
    """Display a message to the user."""
    print(f"\n{message}")

def display_user(user: Vertex):
    """Display a single user's information."""
    print(f"ID: {user.id}")
    print(f"Name: {user.name}")
    print(f"Role: {user.role.capitalize()}")
    print("-" * 30)

def display_user_list(users: List[Vertex], title: str):
    """Display a list of users with a title."""
    if not users:
        print(f"\nNo {title.lower()} found.")
        return
    
    print(f"\n=== {title.upper()} ===")
    for i, user in enumerate(users, 1):
        print(f"{i}. {user.name} ({user.role.capitalize()}) - ID: {user.id}")

def display_followers(user_id: str, followers: List[Vertex]):
    """Display a user's followers."""
    if not followers:
        print(f"\nUser {user_id} has no followers.")
        return
    
    print(f"\n=== FOLLOWERS OF USER {user_id.upper()} ===")
    for i, follower in enumerate(followers, 1):
        print(f"{i}. {follower.name} ({follower.role.capitalize()}) - ID: {follower.id}")

def display_following(user_id: str, following: List[Vertex]):
    """Display who a user is following."""
    if not following:
        print(f"\nUser {user_id} is not following anyone.")
        return
    
    print(f"\n=== USERS FOLLOWED BY {user_id.upper()} ===")
    for i, followed in enumerate(following, 1):
        print(f"{i}. {followed.name} ({followed.role.capitalize()}) - ID: {followed.id}")

def display_traversal(user_id: str, user_ids: List[str], traversal_type: str):
    """Display the result of BFS or DFS traversal."""
    if not user_ids:
        print(f"\nNo {traversal_type} traversal possible from user {user_id}.")
        return
    
    print(f"\n=== {traversal_type.upper()} TRAVERSAL FROM USER {user_id.upper()} ===")
    for i, uid in enumerate(user_ids, 1):
        print(f"{i}. {uid}")

def display_users_without_followers(users: List[Vertex]):
    """Display users who don't have any followers."""
    if not users:
        print("\nAll users have at least one follower.")
        return
    
    print("\n=== USERS WITHOUT FOLLOWERS ===")
    for i, user in enumerate(users, 1):
        print(f"{i}. {user.name} ({user.role.capitalize()}) - ID: {user.id}")

def display_most_influential_users(users: List[Tuple[Vertex, int]]):
    """Display the most influential users (most followers)."""
    if not users:
        print("\nNo users to display.")
        return
    
    print("\n=== MOST INFLUENTIAL USERS (MOST FOLLOWERS) ===")
    for i, (user, count) in enumerate(users, 1):
        print(f"{i}. {user.name} - {count} followers - ID: {user.id}")

def display_most_active_users(users: List[Tuple[Vertex, int]]):
    """Display the most active users (following most users)."""
    if not users:
        print("\nNo users to display.")
        return
    
    print("\n=== MOST ACTIVE USERS (FOLLOWING MOST USERS) ===")
    for i, (user, count) in enumerate(users, 1):
        print(f"{i}. {user.name} - following {count} users - ID: {user.id}")

def display_menu():
    """Display the main menu."""
    print("\n=== CAMPUSNET SOCIAL NETWORK ===")
    print("1. Add User")
    print("2. Remove User")
    print("3. Follow User")
    print("4. Unfollow User")
    print("5. View User Details")
    print("6. List All Users")
    print("7. Show User's Followers")
    print("8. Show Who a User Follows")
    print("9. BFS Traversal")
    print("10. DFS Traversal")
    print("11. Show Users Without Followers")
    print("12. Show Most Influential Users")
    print("13. Show Most Active Users")
    print("0. Exit")
    print("-" * 30)
