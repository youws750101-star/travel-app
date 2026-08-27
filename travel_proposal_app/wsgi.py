import sys
import os

# 將專案路徑加入 sys.path
project_home = os.path.dirname(__file__)
if project_home not in sys.path:
    sys.path.insert(0, project_home)

from app import app as application

if __name__ == "__main__":
    application.run()
