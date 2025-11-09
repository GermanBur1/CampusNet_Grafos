from typing import List, Optional, Tuple
from model.graph import Graph, Vertex
from view.view import (
    display_message, display_user, display_user_list, display_followers,
    display_following, display_traversal, display_users_without_followers,
    display_most_influential_users, display_most_active_users, display_menu
)

class CampusNetController:
    """
    Controller for the CampusNet social network application.
    Handles the business logic and coordinates between the model and view.
    """
    
    def __init__(self):
        """Initialize the controller with a new Graph instance."""
        self.graph = Graph()
    
    def add_user(self, user_id: str, name: str, role: str) -> bool:
        """
        Add a new user to the network.
        
        Args:
            user_id: Unique identifier for the user
            name: Full name of the user
            role: User role (estudiante, profesor, egresado)
            
        Returns:
            bool: True if user was added successfully, False otherwise
        """
        role_lower = role.lower()
        if role_lower not in ["estudiante", "profesor", "egresado"]:
            display_message("Error: Role must be 'estudiante', 'profesor', or 'egresado'")
            return False
            
        if self.graph.add_user(user_id, name, role_lower):
            display_message(f"User {name} added successfully with ID: {user_id}")
            return True
        else:
            display_message(f"Error: User with ID {user_id} already exists")
            return False
    
    def remove_user(self, user_id: str) -> bool:
        """
        Remove a user from the network.
        
        Args:
            user_id: ID of the user to remove
            
        Returns:
            bool: True if user was removed, False if user didn't exist
        """
        if self.graph.remove_user(user_id):
            display_message(f"User {user_id} removed successfully")
            return True
        else:
            display_message(f"Error: User with ID {user_id} not found")
            return False
    
    def follow_user(self, follower_id: str, followed_id: str) -> bool:
        """
        Create a follow relationship between two users.
        
        Args:
            follower_id: ID of the user who wants to follow
            followed_id: ID of the user to be followed
            
        Returns:
            bool: True if the follow was successful, False otherwise
        """
        if follower_id == followed_id:
            display_message("Error: A user cannot follow themselves")
            return False
            
        if not self.graph.get_user(follower_id):
            display_message(f"Error: User {follower_id} not found")
            return False
            
        if not self.graph.get_user(followed_id):
            display_message(f"Error: User {followed_id} not found")
            return False
            
        if self.graph.follow(follower_id, followed_id):
            display_message(f"User {follower_id} is now following {followed_id}")
            return True
        else:
            display_message(f"User {follower_id} is already following {followed_id}")
            return False
    
    def unfollow_user(self, follower_id: str, followed_id: str) -> bool:
        """
        Remove a follow relationship between two users.
        
        Args:
            follower_id: ID of the user who wants to unfollow
            followed_id: ID of the user to be unfollowed
            
        Returns:
            bool: True if the unfollow was successful, False otherwise
        """
        if not self.graph.get_user(follower_id):
            display_message(f"Error: User {follower_id} not found")
            return False
            
        if not self.graph.get_user(followed_id):
            display_message(f"Error: User {followed_id} not found")
            return False
            
        if self.graph.unfollow(follower_id, followed_id):
            display_message(f"User {follower_id} has unfollowed {followed_id}")
            return True
        else:
            display_message(f"User {follower_id} was not following {followed_id}")
            return False
    
    def view_user_details(self, user_id: str) -> bool:
        """
        Display detailed information about a user.
        
        Args:
            user_id: ID of the user to view
            
        Returns:
            bool: True if user was found, False otherwise
        """
        user = self.graph.get_user(user_id)
        if user:
            display_user(user)
            return True
        else:
            display_message(f"Error: User {user_id} not found")
            return False
    
    def list_all_users(self) -> List[Vertex]:
        """
        Get a list of all users in the network.
        
        Returns:
            List[Vertex]: List of all user vertices
        """
        users = self.graph.get_all_users()
        display_user_list(users, "All Users")
        return users
    
    def show_followers(self, user_id: str) -> List[Vertex]:
        """
        Display all followers of a user.
        
        Args:
            user_id: ID of the user
            
        Returns:
            List[Vertex]: List of followers, or empty list if user not found
        """
        if not self.graph.get_user(user_id):
            display_message(f"Error: User {user_id} not found")
            return []
            
        follower_ids = self.graph.get_followers(user_id)
        followers = [self.graph.get_user(uid) for uid in follower_ids 
                    if self.graph.get_user(uid) is not None]
        display_followers(user_id, followers)
        return followers
    
    def show_following(self, user_id: str) -> List[Vertex]:
        """
        Display all users that a user is following.
        
        Args:
            user_id: ID of the user
            
        Returns:
            List[Vertex]: List of followed users, or empty list if user not found
        """
        if not self.graph.get_user(user_id):
            display_message(f"Error: User {user_id} not found")
            return []
            
        following_ids = self.graph.get_following(user_id)
        following = [self.graph.get_user(uid) for uid in following_ids 
                    if self.graph.get_user(uid) is not None]
        display_following(user_id, following)
        return following
    
    def bfs_traversal(self, start_id: str) -> List[str]:
        """
        Perform BFS starting from a user and display the result.
        
        Args:
            start_id: ID of the starting user
            
        Returns:
            List[str]: List of user IDs in BFS order, or empty list if user not found
        """
        if not self.graph.get_user(start_id):
            display_message(f"Error: User {start_id} not found")
            return []
            
        traversal = self.graph.bfs(start_id)
        display_traversal(start_id, traversal, "BFS")
        return traversal
    
    def dfs_traversal(self, start_id: str) -> List[str]:
        """
        Perform DFS starting from a user and display the result.
        
        Args:
            start_id: ID of the starting user
            
        Returns:
            List[str]: List of user IDs in DFS order, or empty list if user not found
        """
        if not self.graph.get_user(start_id):
            display_message(f"Error: User {start_id} not found")
            return []
            
        traversal = self.graph.dfs(start_id)
        display_traversal(start_id, traversal, "DFS")
        return traversal
    
    def show_users_without_followers(self) -> List[Vertex]:
        """
        Display all users who don't have any followers.
        
        Returns:
            List[Vertex]: List of users without followers
        """
        users = self.graph.get_users_without_followers()
        display_users_without_followers(users)
        return users
    
    def show_most_influential_users(self, n: int = 3) -> List[Tuple[Vertex, int]]:
        """
        Display the most followed users in the network.
        
        Args:
            n: Number of top users to display (default: 3)
            
        Returns:
            List[Tuple[Vertex, int]]: List of (user, follower_count) tuples
        """
        influential = self.graph.get_most_influential_users(n)
        display_most_influential_users(influential)
        return influential
    
    def show_most_active_users(self, n: int = 3) -> List[Tuple[Vertex, int]]:
        """
        Display the users who follow the most other users.
        
        Args:
            n: Number of top users to display (default: 3)
            
        Returns:
            List[Tuple[Vertex, int]]: List of (user, following_count) tuples
        """
        active = self.graph.get_most_active_users(n)
        display_most_active_users(active)
        return active
    
    def run(self):
        """Run the main application loop."""
        while True:
            display_menu()
            try:
                choice = input("\nEnter your choice (0-13): ").strip()
                
                if choice == "0":
                    display_message("Goodbye!")
                    break
                    
                elif choice == "1":
                    # Add User
                    user_id = input("Enter user ID: ").strip()
                    name = input("Enter user name: ").strip()
                    role = input("Enter user role (estudiante/profesor/egresado): ").strip()
                    self.add_user(user_id, name, role)
                    
                elif choice == "2":
                    # Remove User
                    user_id = input("Enter user ID to remove: ").strip()
                    self.remove_user(user_id)
                    
                elif choice == "3":
                    # Follow User
                    follower_id = input("Enter follower's user ID: ").strip()
                    followed_id = input("Enter user ID to follow: ").strip()
                    self.follow_user(follower_id, followed_id)
                    
                elif choice == "4":
                    # Unfollow User
                    follower_id = input("Enter follower's user ID: ").strip()
                    followed_id = input("Enter user ID to unfollow: ").strip()
                    self.unfollow_user(follower_id, followed_id)
                    
                elif choice == "5":
                    # View User Details
                    user_id = input("Enter user ID to view: ").strip()
                    self.view_user_details(user_id)
                    
                elif choice == "6":
                    # List All Users
                    self.list_all_users()
                    
                elif choice == "7":
                    # Show User's Followers
                    user_id = input("Enter user ID to see followers: ").strip()
                    self.show_followers(user_id)
                    
                elif choice == "8":
                    # Show Who a User Follows
                    user_id = input("Enter user ID to see who they follow: ").strip()
                    self.show_following(user_id)
                    
                elif choice == "9":
                    # BFS Traversal
                    user_id = input("Enter starting user ID for BFS: ").strip()
                    self.bfs_traversal(user_id)
                    
                elif choice == "10":
                    # DFS Traversal
                    user_id = input("Enter starting user ID for DFS: ").strip()
                    self.dfs_traversal(user_id)
                    
                elif choice == "11":
                    # Show Users Without Followers
                    self.show_users_without_followers()
                    
                elif choice == "12":
                    # Show Most Influential Users
                    try:
                        n = int(input("Enter number of top users to show (default: 3): ").strip() or "3")
                        self.show_most_influential_users(n)
                    except ValueError:
                        display_message("Invalid input. Please enter a valid number.")
                        
                elif choice == "13":
                    # Show Most Active Users
                    try:
                        n = int(input("Enter number of top users to show (default: 3): ").strip() or "3")
                        self.show_most_active_users(n)
                    except ValueError:
                        display_message("Invalid input. Please enter a valid number.")
                        
                else:
                    display_message("Invalid choice. Please try again.")
                    
            except KeyboardInterrupt:
                display_message("\nOperation cancelled.")
                break
            except Exception as e:
                display_message(f"An error occurred: {str(e)}")
