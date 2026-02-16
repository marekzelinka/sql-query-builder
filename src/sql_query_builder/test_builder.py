import textwrap

from .builder import Query


def test_query_simple():
    query = (
        Query()
        .SELECT("select")
        .FROM("from-one", "from-two")
        .WHERE("where-one", "where-two")
    )
    assert str(query) == textwrap.dedent(
        """\
        SELECT
            select
        FROM
            from-one,
            from-two
        WHERE
            where-one AND
            where-two
        """
    )
