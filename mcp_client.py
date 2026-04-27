# mcp_client.py
from mcp_server import fetch_github_file

def get_context(repo, file_path):
    return fetch_github_file(repo, file_path)