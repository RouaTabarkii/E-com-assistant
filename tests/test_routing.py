from src.agent.routing import MAX_SQL_ATTEMPTS, after_sql


def test_hybrid_question_goes_to_retrieval_after_sql():
    assert after_sql({"route": "both", "sql_attempts": 1, "sql_error": ""}) == "retrieve"


def test_sql_only_question_goes_to_synthesis():
    assert after_sql({"route": "sql", "sql_attempts": 1, "sql_error": ""}) == "synthesize"


def test_sql_error_is_retried():
    assert after_sql({"route": "both", "sql_attempts": 1, "sql_error": "boom"}) == "retry"


def test_hybrid_still_reads_policies_when_sql_keeps_failing():
    state = {"route": "both", "sql_attempts": MAX_SQL_ATTEMPTS, "sql_error": "boom"}
    assert after_sql(state) == "retrieve"
