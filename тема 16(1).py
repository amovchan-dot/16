def _init_schema(self):
    self.conn.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            login TEXT UNIQUE NOT NULL,
            role TEXT NOT NULL, -- 'Студент', 'Викладач', 'Адміністратор'
            group_code TEXT DEFAULT 'Ік-51',
            is_blocked INTEGER DEFAULT 0
        );

        CREATE TABLE IF NOT EXISTS courses (
            course_id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            is_active INTEGER DEFAULT 1,
            content TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS test_questions (
            question_id INTEGER PRIMARY KEY AUTOINCREMENT,
            course_id INTEGER NOT NULL,
            difficulty TEXT NOT NULL,
            bit_width INTEGER NOT NULL,
            is_signed INTEGER NOT NULL,
            operation TEXT NOT NULL,
            operand_a INTEGER NOT NULL,
            operand_b INTEGER NOT NULL,
            correct_answer TEXT NOT NULL,
            hint_text TEXT NOT NULL,
            status TEXT DEFAULT 'Активний',
            FOREIGN KEY (course_id) REFERENCES courses(course_id)
        );

        CREATE TABLE IF NOT EXISTS attempt_logs (
            log_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            student_name TEXT NOT NULL,
            group_code TEXT NOT NULL,
            mode TEXT NOT NULL,
            task_text TEXT NOT NULL,
            user_answer TEXT NOT NULL,
            expected_answer TEXT NOT NULL,
            is_correct INTEGER NOT NULL,
            error_category TEXT,
            duration_sec INTEGER NOT NULL,
            created_at TEXT NOT NULL
        );
    """)
    self.conn.commit()