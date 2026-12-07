"""Allocate Gênesis Dot letters using only authenticated GitHub metadata."""
import json
import os
import re
import urllib.error
import urllib.parse
import urllib.request

REPO = "Sllay/Genesis"
ISSUE = 17
OWNER_ID = 111204851
COMMAND = "/genesis entrar"
BOT_ID = 41898282
MARKER = "<!-- genesis-dot-registry:v1 "
SEED = {356778599: "C"}
ASSOCIATIONS = {"OWNER", "COLLABORATOR", "MEMBER"}
ROLES = {"write", "maintain", "admin"}
LOGIN = re.compile(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})\Z")
ASSIGNMENT = re.compile(r"<!-- genesis-dot-registry:v1 ([1-9][0-9]*) ([1-9][0-9]*) ([A-Z]+) -->")
STAMP = re.compile(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ")


def uint(value):
    return type(value) is int and value > 0


def index(letter):
    number = 0
    for ch in letter:
        number = number * 26 + ord(ch) - 64
    return number


def letter(number):
    result = ""
    while number:
        number, remainder = divmod(number - 1, 26)
        result = chr(65 + remainder) + result
    return result


def actor(comment):
    return comment.get("user") or {}


def unchanged(comment):
    return (isinstance(comment.get("created_at"), str)
            and STAMP.fullmatch(comment["created_at"])
            and comment["created_at"] == comment.get("updated_at"))


def candidate(comment):
    user = actor(comment)
    return (comment.get("body") == COMMAND and unchanged(comment)
            and comment.get("author_association") in ASSOCIATIONS
            and user.get("type") == "User"
            and uint(user.get("id")) and user["id"] != OWNER_ID
            and isinstance(user.get("login"), str) and LOGIN.fullmatch(user["login"])
            and uint(comment.get("id")))


def verified(permission, user_id):
    return (uint(user_id) and permission.get("permission") in ROLES
            and (permission.get("user") or {}).get("id") == user_id)


def validate_issue(issue):
    user = issue.get("user") or {}
    if (issue.get("number") != ISSUE or issue.get("state") != "open"
            or "pull_request" in issue or user.get("id") != OWNER_ID
            or user.get("type") != "User"):
        raise ValueError("A issue canônica de cadastro não pôde ser verificada.")


def plan(comments, verify):
    """Return the eligible pending assignments, in canonical insertion order."""
    roster = dict(SEED)
    taken = {"A", "B", "C"}
    receipts = set()
    for comment in comments:
        user = actor(comment)
        body = comment.get("body") or ""
        if (user.get("type") != "Bot" or user.get("id") != BOT_ID
                or user.get("login") != "github-actions[bot]"
                or not body.startswith(MARKER)):
            continue
        match = ASSIGNMENT.fullmatch(body.split("\n", 1)[0])
        if not match or not unchanged(comment):
            raise ValueError("Registro do bot inválido; recuse a alocação.")
        request_id, user_id, key = match.groups()
        request_id, user_id = int(request_id), int(user_id)
        if (request_id in receipts or user_id == OWNER_ID
                or (user_id in roster and roster[user_id] != key)
                or (key in taken and roster.get(user_id) != key)
                or len(key) > 4):
            raise ValueError("Cadastro duplicado ou letra reservada; recuse a alocação.")
        roster[user_id] = key
        taken.add(key)
        receipts.add(request_id)

    cursor = max(map(index, taken)) + 1
    for request in sorted((c for c in comments if candidate(c)),
                          key=lambda c: (c["created_at"], c["id"])):
        if request["id"] in receipts:
            continue
        user = actor(request)
        if not verify(user["login"], user["id"]):
            continue
        key = roster.get(user["id"])
        if key is None:
            key = letter(cursor)
            if len(key) > 4:
                raise ValueError("Registro de letras cheio.")
            cursor += 1
            roster[user["id"]] = key
        yield request["id"], user["id"], key


def api(path, data=None, *, absence_ok=False):
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "Authorization": "Bearer " + os.environ["GH_TOKEN"],
    }
    req = urllib.request.Request(
        "https://api.github.com" + path, headers=headers,
        data=None if data is None else json.dumps(data).encode("utf-8"))
    if data is not None:
        req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=15) as response:
            return json.load(response)
    except urllib.error.HTTPError as error:
        if error.code == 404 and absence_ok:
            return None
        raise RuntimeError(f"API do GitHub: HTTP {error.code}") from None


def eligible(login, user_id):
    permission = api(f"/repos/{REPO}/collaborators/{urllib.parse.quote(login, safe='')}/permission",
                     absence_ok=True)
    return verified(permission or {}, user_id)


def record(request_id, user_id, key):
    return (f"{MARKER}{request_id} {user_id} {key} -->\n"
            f"Cadastro confirmado: **Dot {key}**. "
            f"[Pedido original](#issuecomment-{request_id}). "
            "Esta letra identifica a conta GitHub, não a conta ChatGPT. "
            "Leia o AGENTS.md e confira a fila antes de assumir uma tarefa.")


def main():
    if os.environ.get("GITHUB_REPOSITORY") != REPO:
        raise ValueError("Repositório não autorizado.")
    route = f"/repos/{REPO}/issues/{ISSUE}"
    validate_issue(api(route))
    comments = []
    for page in range(1, 101):
        found = api(f"{route}/comments?per_page=100&page={page}")
        comments.extend(found)
        if len(found) < 100:
            break
    else:
        raise ValueError("Paginação de cadastro incompleta.")
    for request_id, user_id, key in plan(comments, eligible):
        api(f"{route}/comments", {"body": record(request_id, user_id, key)})


if __name__ == "__main__":
    main()
