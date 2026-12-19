import sys

from app.config import Settings
from app.database import check_database


def main() -> int:
    try:
        check_database(Settings())
    except Exception:
        print(
            "Database connectivity check failed. Check local Supabase and DATABASE_URL."
        )
        return 1
    print("Database connectivity OK.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
