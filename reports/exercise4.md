# Bug reports for exercise4.py

Line: 4
Problem: The password "admin123" is hardcoded in the code, which is a security vulnerability.
Example: "admin123" is written in the file, expected it not to be in the file.
Fix: ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "")

Line: 14
Problem: The SQL query is vulnerable to SQL injection because it uses string concatenation without escaping.
Example: find_user(db, "x' OR '1'='1") returns a row, expected None.
Fix: return db.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
