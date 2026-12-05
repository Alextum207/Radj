"""Local usernames that map to a persona in policy.yaml.

There is no registration endpoint. Create accounts only from this CLI:

    python users.py add <username> <persona>    # password via getpass, twice
    python users.py list                        # username, persona, created_at
    python users.py remove <username>

RADJ_USERS_DB is the sqlite file (default solution/data/users.db, git-ignored).
RADJ_USERS_SEED may be 'user:persona:password;...' for a local demo. Never commit
that value, and never put it in a file that is tracked.

Login only selects the persona. check() and redacted() are unchanged, and later
requests still learn who the caller is from the token or cookie alone.
"""
import datetime as dt, getpass, hashlib, hmac, os, secrets, sqlite3, sys
from pathlib import Path

import yaml

from core import HERE

ITERATIONS = 200_000
_DUMMY_SALT = secrets.token_bytes(16)
_DUMMY_HASH = None  # one pbkdf2 of a random secret, filled on first verify


def db_path():
    raw = os.environ.get("RADJ_USERS_DB", "").strip()
    if raw:
        return Path(raw)
    return Path(__file__).resolve().parent.parent / "data" / "users.db"


def policy_personas():
    """Persona map from policy.yaml, loaded the same way as Platform.reload (yaml.safe_load, then 'personas')."""
    loaded = yaml.safe_load((HERE / "policy.yaml").read_text(encoding="utf-8"))
    personas = loaded.get("personas") if isinstance(loaded, dict) else None
    if not isinstance(personas, dict):
        raise ValueError("policy.yaml has no personas")
    return personas


def _dummy_hash():
    """Hash a throwaway secret once so an unknown username still pays for one compare."""
    global _DUMMY_HASH
    if _DUMMY_HASH is None:
        _DUMMY_HASH = hashlib.pbkdf2_hmac("sha256", secrets.token_bytes(32), _DUMMY_SALT, ITERATIONS)
    return _DUMMY_HASH


def _now():
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()


def _connect(seed=True):
    path = db_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(path)
    con.execute(
        "create table if not exists users ("
        "username TEXT UNIQUE NOT NULL, salt BLOB, pw_hash BLOB, iterations INT, "
        "persona TEXT NOT NULL, created_at TEXT)")
    con.commit()
    if seed:
        _apply_seed(con)
    return con


def _parse_seed(raw):
    entries = []
    for part in raw.split(";"):
        part = part.strip()
        if not part:
            continue
        bits = part.split(":", 2)
        if len(bits) != 3 or not bits[0] or not bits[1]:
            raise ValueError("RADJ_USERS_SEED entries must be user:persona:password")
        entries.append((bits[0], bits[1], bits[2]))
    return entries


def _apply_seed(con):
    """Insert demo users from RADJ_USERS_SEED. Existing usernames are left as they are. The value is never printed."""
    raw = os.environ.get("RADJ_USERS_SEED", "")
    if not raw.strip():
        return
    entries = _parse_seed(raw)
    known = policy_personas()
    for username, persona, password in entries:
        if persona not in known:
            raise ValueError(f"unknown persona: {persona}")
        if password == "":
            raise ValueError(f"empty password for user: {username}")
    for username, persona, password in entries:
        if con.execute("select 1 from users where username = ?", (username,)).fetchone():
            continue
        try:
            _insert(con, username, password, persona)
        except sqlite3.IntegrityError:
            continue
    con.commit()


def _insert(con, username, password, persona):
    salt = secrets.token_bytes(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, ITERATIONS)
    con.execute(
        "insert into users (username, salt, pw_hash, iterations, persona, created_at) values (?, ?, ?, ?, ?, ?)",
        (username, salt, digest, ITERATIONS, persona, _now()))


def add_user(username, password, persona):
    """Store a user. Raises ValueError when the persona is not in policy.yaml or the username is taken."""
    if not isinstance(username, str) or username == "" or username != username.strip() or any(c in username for c in "\r\n\t"):
        raise ValueError("username must be a single non-empty line")
    if not isinstance(password, str) or password == "":
        raise ValueError("password must not be empty")
    if len(password) > 1024:
        raise ValueError("password is too long")
    if persona not in policy_personas():
        raise ValueError(f"unknown persona: {persona}")
    con = _connect(seed=False)
    try:
        if con.execute("select 1 from users where username = ?", (username,)).fetchone():
            raise ValueError(f"user already exists: {username}")
        _insert(con, username, password, persona)
        con.commit()
    finally:
        con.close()


def verify(username, password):
    """The persona id, or None. An unknown username is hashed against a dummy salt so it is not faster."""
    _dummy_hash()
    if not isinstance(username, str):
        username = ""
    force_fail = not isinstance(password, str) or len(password) > 1024
    if not isinstance(password, str):
        password = ""
    elif len(password) > 1024:
        password = password[:1024]
    con = _connect()
    try:
        row = con.execute(
            "select salt, pw_hash, iterations, persona from users where username = ?", (username,)).fetchone()
    finally:
        con.close()
    if row is None:
        salt, expected, iterations, persona = _DUMMY_SALT, _dummy_hash(), ITERATIONS, None
    else:
        salt, expected, iterations, persona = bytes(row[0]), bytes(row[1]), int(row[2] or 0), row[3]
        if iterations < 1:
            iterations, persona = ITERATIONS, None
            expected = _dummy_hash()
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, iterations)
    try:
        ok = hmac.compare_digest(digest, expected)
    except (TypeError, ValueError):
        ok = False
    if force_fail or not ok or not persona:
        return None
    return persona


def list_users():
    """(username, persona, created_at) only. Hashes are not selected."""
    con = _connect()
    try:
        return con.execute("select username, persona, created_at from users order by username").fetchall()
    finally:
        con.close()


def format_list(rows):
    return "".join(f"{username}\t{persona}\t{created}\n" for username, persona, created in rows)


def remove_user(username):
    con = _connect(seed=False)
    try:
        cur = con.execute("delete from users where username = ?", (username,))
        con.commit()
        return cur.rowcount > 0
    finally:
        con.close()


def _prompt_password():
    first = getpass.getpass("Password: ")
    second = getpass.getpass("Repeat password: ")
    if first != second:
        raise ValueError("passwords do not match")
    if first == "":
        raise ValueError("password must not be empty")
    return first


def main(argv=None):
    import argparse
    parser = argparse.ArgumentParser(prog="users.py", description="Map a local username to a persona in policy.yaml")
    sub = parser.add_subparsers(dest="cmd", required=True)
    add = sub.add_parser("add", help="create a user; the password is prompted twice and not echoed")
    add.add_argument("username")
    add.add_argument("persona")
    sub.add_parser("list", help="print username, persona and created_at")
    rm = sub.add_parser("remove")
    rm.add_argument("username")
    args = parser.parse_args(argv)
    try:
        if args.cmd == "add":
            add_user(args.username, _prompt_password(), args.persona)
        elif args.cmd == "list":
            sys.stdout.write(format_list(list_users()))
        elif args.cmd == "remove":
            if not remove_user(args.username):
                print("no such user", file=sys.stderr)
                return 1
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
