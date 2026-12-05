"""Password login against a temp RADJ_USERS_DB. Persona login stays on unless RADJ_DEMO_LOGIN=0.

Run from solution/platform:  python test_login.py
The live server is not required for this file. test_access.py and test_api.py still need it.
"""
import os, sqlite3, tempfile

_fd, _DB = tempfile.mkstemp(prefix="radj-users-", suffix=".db")
os.close(_fd)
os.environ["RADJ_USERS_DB"] = _DB
os.environ["RADJ_DEMO_LOGIN"] = "1"
os.environ.pop("RADJ_USERS_SEED", None)

import getpass  # noqa: E402

from starlette.testclient import TestClient  # noqa: E402

import server  # noqa: E402
import users  # noqa: E402

PASSWORD = "test-password-not-a-secret"
OTHER = "different-test-password"


def headers_without_date(resp):
    return [(k, v) for k, v in resp.headers.items() if k.lower() != "date"]


def main():
    users.add_user("ada", PASSWORD, "delphine")
    users.add_user("teo", OTHER, "teodoro")
    try:
        users.add_user("ghost", PASSWORD, "not-a-persona")
        raise SystemExit("unknown persona was stored")
    except ValueError as exc:
        assert "not-a-persona" in str(exc) and PASSWORD not in str(exc)
    assert users.verify("ghost", PASSWORD) is None
    con = sqlite3.connect(_DB)
    assert con.execute("select count(*) from users where username = 'ghost'").fetchone()[0] == 0
    stored = con.execute("select length(salt), iterations from users").fetchall()
    assert stored and all(n == 16 and k >= 200_000 for n, k in stored)
    con.close()

    saved = getpass.getpass
    getpass.getpass = lambda prompt="": PASSWORD
    try:
        assert users.main(["add", "cli-ghost", "no-such-persona"]) == 1
    finally:
        getpass.getpass = saved
    assert "cli-ghost" not in {row[0] for row in users.list_users()}

    with TestClient(server.build_app()) as client:
        demo = client.post("/api/login", json={"persona": "delphine"})
        pw = client.post("/api/login", json={"username": "ada", "password": PASSWORD})
        assert demo.status_code == 200 and pw.status_code == 200
        assert pw.content == demo.content
        assert headers_without_date(pw) == headers_without_date(demo)
        assert pw.json()["token"] == server.P.personas["delphine"]["token"]
        assert pw.json()["persona"]["id"] == "delphine"
        assert "httponly" in pw.headers["set-cookie"].lower()
        assert "samesite=strict" in pw.headers["set-cookie"].lower()
        print("login ok: password login body matches persona login")
        print("SUCCESS", pw.content.decode())

        bad = client.post("/api/login", json={"username": "ada", "password": "wrong-password"})
        assert bad.status_code == 401 and bad.json() == {"error": "invalid_credentials"}
        print("login ok: wrong password 401 invalid_credentials")
        print("UNAUTHORIZED", bad.content.decode())

        unknown = client.post("/api/login", json={"username": "nobody", "password": PASSWORD})
        assert unknown.status_code == 401
        assert unknown.content == bad.content
        assert headers_without_date(unknown) == headers_without_date(bad)
        print("login ok: unknown user byte-identical")

        mapped = client.post("/api/login", json={"username": "teo", "password": OTHER})
        assert mapped.status_code == 200
        who = client.get("/api/whoami", headers={"Authorization": "Bearer " + mapped.json()["token"]})
        assert who.status_code == 200 and who.json()["persona"]["id"] == "teodoro"
        assert mapped.json()["persona"]["id"] == "teodoro"
        assert mapped.json()["token"] == server.P.personas["teodoro"]["token"]
        print("login ok: whoami persona matches")

        os.environ["RADJ_DEMO_LOGIN"] = "0"
        blocked = client.post("/api/login", json={"persona": "delphine"})
        assert blocked.status_code == 401 and blocked.content == bad.content
        assert headers_without_date(blocked) == headers_without_date(bad)
        ui = client.post("/login", data={"pid": "delphine"}, follow_redirects=False)
        assert ui.status_code == blocked.status_code and ui.content == blocked.content
        assert headers_without_date(ui) == headers_without_date(blocked)
        assert not any(k.lower() == "set-cookie" and "token=" in v for k, v in ui.headers.items())
        still = client.post("/api/login", json={"username": "ada", "password": PASSWORD})
        assert still.status_code == 200 and still.json()["persona"]["id"] == "delphine"
        os.environ["RADJ_DEMO_LOGIN"] = "1"
        again = client.post("/api/login", json={"persona": "delphine"})
        assert again.status_code == 200 and again.content == demo.content
        assert client.post("/api/login", json={"persona": "nobody"}).status_code == 400
        classic = client.post("/login", data={"pid": "delphine"}, follow_redirects=False)
        assert classic.status_code == 303 and server.P.personas["delphine"]["token"] in classic.headers["set-cookie"]
        print("login ok: RADJ_DEMO_LOGIN=0 blocks persona login")
        print("login ok: RADJ_DEMO_LOGIN=0 blocks POST /login")

    salts = []
    compared = []
    real_hash = users.hashlib.pbkdf2_hmac
    real_cmp = users.hmac.compare_digest

    def wrapped(name, password, salt, iterations, dklen=None):
        salts.append(salt)
        return real_hash(name, password, salt, iterations, dklen)

    def wrapped_cmp(a, b):
        compared.append(True)
        return real_cmp(a, b)

    users.hashlib.pbkdf2_hmac = wrapped
    users.hmac.compare_digest = wrapped_cmp
    try:
        assert users.verify("still-nobody", PASSWORD) is None
    finally:
        users.hashlib.pbkdf2_hmac = real_hash
        users.hmac.compare_digest = real_cmp
    assert salts and salts[-1] == users._DUMMY_SALT and compared

    import io, contextlib
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        assert users.main(["list"]) == 0
    text = buf.getvalue()
    assert "ada\tdelphine\t" in text and "teo\tteodoro\t" in text
    assert PASSWORD not in text and OTHER not in text
    con = sqlite3.connect(_DB)
    for salt, digest in con.execute("select hex(salt), hex(pw_hash) from users"):
        assert salt.lower() not in text.lower() and digest.lower() not in text.lower()
    con.close()
    assert "pw_hash" not in text and "salt" not in text
    print("login ok: list has no password or hash")
    print("login ok")


if __name__ == "__main__":
    try:
        main()
    finally:
        try:
            os.remove(_DB)
        except OSError:
            pass
