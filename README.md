# SQL Query Builder

A simple SQL query builder:

- supports `SELECT` with conditional `WITH`, `WHERE`, `ORDER BY`, `JOIN` etc.
- exposes the names of the result columns (for scrolling window queries)
- easy to use, understand and maintain

## Usage

```Python
query = Query()
query.SELECT('one').FROM('table')
print(query)
```

```SQL
SELECT
    one
FROM
    table
```


```Python
query.SELECT('two').WHERE('condition')
print(query)
```

```SQL
SELECT
    one,
    two
FROM
    table
WHERE
    condition
```

## Trade-offs

- No needless customization. We can change the code directly if we need to.
- No other features except the known requirements. We can add new ones when we need them.
- No effort to support other syntax than **SQLite**.
- No extensive testing. We can rely on the exising comprehensive functional tests.
- No SQL validation. The database does this already.
- However, it would be nice to get at least a little error checking. No need for custom exceptions, any kind is acceptable – they should come up only during development and testing anyway.

## Data representation

Queries can be represented as plain data structures:

```SQL
SELECT
    one,
    two
FROM
    table
WHERE
    condition AND
    another-condition
```

```Python
{
    'SELECT': [
        'one',
        'two',
    ],
    'FROM': [
        'table',
    ],
    'WHERE': [
        'condition',
        'another-condition',
    ],
}
```
