from typing import Dict, List, Set, Optional
from collections import deque

class Vertex:
    """
    Represents a user in the CampusNet social network.
    """
    def __init__(self, user_id: str, name: str, role: str):
        """
        Initialize a new user vertex.
        
        Args:
            user_id: Unique identifier for the user
            name: Full name of the user
            role: User role (estudiante, profesor, egresado)
        """
        self.id = user_id
        self.name = name
        self.role = role.lower()
        self.following: Set[str] = set()  # Users this user follows
        
    def follow(self, user_id: str) -> bool:
        """
        Add a follow relationship to another user.
        
        Args:
            user_id: ID of the user to follow
            
        Returns:
            bool: True if the follow was added, False if already following
        """
        if user_id != self.id and user_id not in self.following:
            self.following.add(user_id)
            return True
        return False
    
    def unfollow(self, user_id: str) -> bool:
        """
        Remove a follow relationship.
        
        Args:
            user_id: ID of the user to unfollow
            
        Returns:
            bool: True if the user was unfollowed, False if not following
        """
        if user_id in self.following:
            self.following.remove(user_id)
            return True
        return False
    
    def __str__(self):
        return f"{self.name} ({self.role})"


class Graph:
    """
    Directed graph representing the CampusNet social network.
    """
    def __init__(self):
        self.vertices: Dict[str, Vertex] = {}
        
    def add_user(self, user_id: str, name: str, role: str) -> bool:
        """
        Add a new user to the network.
        
        Args:
            user_id: Unique identifier for the user
            name: Full name of the user
            role: User role (estudiante, profesor, egresado)
            
        Returns:
            bool: True if user was added, False if user_id already exists
        """
        if user_id not in self.vertices:
            self.vertices[user_id] = Vertex(user_id, name, role)
            return True
        return False
    
    def remove_user(self, user_id: str) -> bool:
        """
        Remove a user from the network.
        
        Args:
            user_id: ID of the user to remove
            
        Returns:
            bool: True if user was removed, False if user didn't exist
        """
        if user_id in self.vertices:
            # Remove user from everyone's following lists
            for vertex in self.vertices.values():
                vertex.unfollow(user_id)
            # Remove the user
            del self.vertices[user_id]
            return True
        return False
    
    def follow(self, follower_id: str, followed_id: str) -> bool:
        """
        Create a follow relationship between two users.
        
        Args:
            follower_id: ID of the user who wants to follow
            followed_id: ID of the user to be followed
            
        Returns:
            bool: True if the follow was successful, False otherwise
        """
        if follower_id in self.vertices and followed_id in self.vertices:
            return self.vertices[follower_id].follow(followed_id)
        return False
    
    def unfollow(self, follower_id: str, followed_id: str) -> bool:
        """
        Remove a follow relationship between two users.
        
        Args:
            follower_id: ID of the user who wants to unfollow
            followed_id: ID of the user to be unfollowed
            
        Returns:
            bool: True if the unfollow was successful, False otherwise
        """
        if follower_id in self.vertices:
            return self.vertices[follower_id].unfollow(followed_id)
        return False
    
    def get_user(self, user_id: str) -> Optional[Vertex]:
        """
        Get a user by ID.
        
        Args:
            user_id: ID of the user to retrieve
            
        Returns:
            Optional[Vertex]: The user vertex if found, None otherwise
        """
        return self.vertices.get(user_id)
    
    def get_all_users(self) -> List[Vertex]:
        """
        Get all users in the network.
        
        Returns:
            List[Vertex]: List of all user vertices
        """
        return list(self.vertices.values())
    
    def get_followers(self, user_id: str) -> List[str]:
        """
        Get all followers of a user.
        
        Args:
            user_id: ID of the user
            
        Returns:
            List[str]: List of user IDs that follow the specified user
        """
        return [uid for uid, vertex in self.vertices.items() 
                if user_id in vertex.following]
    
    def get_following(self, user_id: str) -> List[str]:
        """
        Get all users that a user is following.
        
        Args:
            user_id: ID of the user
            
        Returns:
            List[str]: List of user IDs that the specified user is following
        """
        if user_id in self.vertices:
            return list(self.vertices[user_id].following)
        return []
    
    def bfs(self, start_id: str) -> List[str]:
        """
        Perform Breadth-First Search starting from a user.
        
        Args:
            start_id: ID of the starting user
            
        Returns:
            List[str]: List of user IDs in BFS order
        """
        if start_id not in self.vertices:
            return []
            
        visited = set()
        queue = deque([start_id])
        result = []
        
        while queue:
            user_id = queue.popleft()
            if user_id not in visited:
                visited.add(user_id)
                result.append(user_id)
                # Add all followed users to the queue
                for followed_id in self.vertices[user_id].following:
                    if followed_id not in visited:
                        queue.append(followed_id)
        
        return result
    
    def dfs(self, start_id: str) -> List[str]:
        """
        Perform Depth-First Search starting from a user.
        
        Args:
            start_id: ID of the starting user
            
        Returns:
            List[str]: List of user IDs in DFS order
        """
        if start_id not in self.vertices:
            return []
            
        visited = set()
        result = []
        
        def _dfs(current_id):
            visited.add(current_id)
            result.append(current_id)
            for followed_id in self.vertices[current_id].following:
                if followed_id not in visited:
                    _dfs(followed_id)
        
        _dfs(start_id)
        return result
    
    def get_users_without_followers(self) -> List[Vertex]:
        """
        Get all users who don't have any followers.
        
        Returns:
            List[Vertex]: List of user vertices with no followers
        """
        users_with_followers = set()
        for vertex in self.vertices.values():
            users_with_followers.update(vertex.following)
        
        return [user for user_id, user in self.vertices.items() 
                if user_id not in users_with_followers]
    
    def get_most_influential_users(self, n: int = 3) -> List[tuple[Vertex, int]]:
        """
        Get the most followed users in the network.
        
        Args:
            n: Number of top users to return
            
        Returns:
            List[tuple[Vertex, int]]: List of (user, follower_count) tuples, 
            sorted by follower count in descending order
        """
        follower_counts = {}
        for vertex in self.vertices.values():
            for followed_id in vertex.following:
                follower_counts[followed_id] = follower_counts.get(followed_id, 0) + 1
        
        # Include users with 0 followers
        for user_id in self.vertices:
            if user_id not in follower_counts:
                follower_counts[user_id] = 0
        
        # Sort by follower count (descending) and get top n
        sorted_users = sorted(
            [(self.vertices[user_id], count) 
             for user_id, count in follower_counts.items()],
            key=lambda x: x[1],
            reverse=True
        )
        
        return sorted_users[:n]
    
    def get_most_active_users(self, n: int = 3) -> List[tuple[Vertex, int]]:
        """
        Get the users who follow the most other users.
        
        Args:
            n: Number of top users to return
            
        Returns:
            List[tuple[Vertex, int]]: List of (user, following_count) tuples,
            sorted by following count in descending order
        """
        active_users = [
            (user, len(user.following)) 
            for user in self.vertices.values()
        ]
        
        # Sort by following count (descending) and get top n
        active_users.sort(key=lambda x: x[1], reverse=True)
        return active_users[:n]
