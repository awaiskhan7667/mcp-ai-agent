# mcp_server.py
import requests
import base64

from dotenv import load_dotenv

load_dotenv()


def fetch_github_file(repo, file_path):
    url = f"https://api.github.com/repos/{repo}/contents/{file_path}"
    headers = {
        "Authorization": f"token {GITHUB_TOKEN}",
        "Accept": "application/vnd.github.v3+json"
    }
    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        return None

    data = response.json()
    content = base64.b64decode(data["content"]).decode("utf-8")

    return {
        "source": "github",
        "repo": repo,
        "file_path": file_path,
        "content": content
    }