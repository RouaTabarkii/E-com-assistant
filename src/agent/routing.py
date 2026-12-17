"""Décisions de routage du graphe (sans dépendance externe, donc testables seules)."""

MAX_SQL_ATTEMPTS = 3


def after_sql(state: dict) -> str:
    """Après l'exécution SQL : réessayer, consulter les politiques (hybride) ou synthétiser."""
    if state.get("sql_error") and state.get("sql_attempts", 0) < MAX_SQL_ATTEMPTS:
        return "retry"
    if state.get("route") == "both":
        return "retrieve"
    return "synthesize"
