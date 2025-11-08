#!/usr/bin/env python3
"""
CampusNet Social Network

A command-line application for managing a social network using graph theory.
Users can be students, professors, or alumni, and can follow each other.
The application supports various graph operations like BFS, DFS, and network analysis.
"""

import sys
from controller.controller import CampusNetController


def main():
    """Entry point for the CampusNet application."""
    print("=== Welcome to CampusNet Social Network ===")
    print("Loading application...\n")
    
    try:
        # Initialize and run the controller
        app = CampusNetController()
        app.run()
    except KeyboardInterrupt:
        print("\n\nApplication terminated by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\nAn unexpected error occurred: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
