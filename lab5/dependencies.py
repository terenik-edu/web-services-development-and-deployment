"""dependencies.py - LAB 5: component dependencies of a software system as logic facts (kanren).

Variant 2: payment_service depends on auth_service.
depends_on(A, B) means: component A needs component B to work.

Query results go to stdout (sorted, to compare runs with diff),
environment info goes to stderr (shows where the program is running).
"""

import platform
import socket
import sys
from importlib.metadata import version

from kanren import Relation, conde, facts, run, var

depends_on = Relation()
facts(
    depends_on,
    ("frontend", "api_gateway"),
    ("api_gateway", "order_service"),
    ("order_service", "inventory_service"),
    ("order_service", "payment_service"),
    ("inventory_service", "database"),
    ("payment_service", "auth_service"),  # варіант 2
)

EXPECTED = {
    "frontend": {
        "api_gateway",
        "order_service",
        "inventory_service",
        "payment_service",
        "database",
        "auth_service"
    },
    "auth_service": {
        "payment_service",
        "order_service",
        "api_gateway",
        "frontend"
    },
    "order_service": {
        "inventory_service",
        "payment_service"
    },
}


def dependency(a, b):
    """
    Пряма або транзитивна залежність: A залежить від B безпосередньо
    або через проміжний компонент i, який залежить від B.

    :param a: компонент, що залежить
    :param b: компонент, від якого залежать
    :return: логічна ціль kanren
    """
    i = var()
    return conde(
        [depends_on(a, b)],
        [depends_on(a, i), (dependency, i, b)],
    )


def print_environment() -> None:
    """Виводить параметри середовища виконання у stderr."""
    print(f"Хост: {socket.gethostname()} ({platform.system()} {platform.machine()})", file=sys.stderr)
    print(f"Python: {platform.python_version()} – {sys.executable}", file=sys.stderr)
    print(f"kanren: {version('kanren')}", file=sys.stderr)
    print("-" * 72, file=sys.stderr)


def main() -> None:
    print_environment()
    x = var()
    queries = [
        ("1. Від чого прямо або транзитивно залежить frontend",
         "frontend", run(0, x, dependency("frontend", x))),
        ("2. Що прямо або транзитивно залежить від auth_service",
         "auth_service", run(0, x, dependency(x, "auth_service"))),
        ("3. Від чого безпосередньо залежить order_service",
         "order_service", run(0, x, depends_on("order_service", x))),
    ]
    for title, key, result in queries:
        assert set(result) == EXPECTED[key], f"{title}: {result}"
        print(f"{title} ({len(result)}):")
        print("   " + ", ".join(sorted(result)))
    print("Усі результати збігаються з очікуваними")


if __name__ == "__main__":
    sys.exit(main())
