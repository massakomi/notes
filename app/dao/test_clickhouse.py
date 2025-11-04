
# https://habr.com/ru/articles/953662/

def test_clickhouse_all(client):

    query = """
      select
        if(number % 15 = 0, 'FizzBuzz',
        if(number % 5 = 0, 'Buzz',
        if(number % 3 = 0, 'Fizz',
        toString(number))))
        as FizzBuzz
      from system.numbers
      where number >= 1
      limit 100
      """

    output = []

    query = 'SELECT version();'
    version = client.command(query)
    output.append(f'version: {version}')


    client.command('SHOW CLUSTERS;')
    query = """
    SELECT cluster,
           groupArray(concat(host_name,':',toString(port))) AS hosts
    FROM system.clusters
    GROUP BY cluster
    ORDER BY cluster
    """
    results = client.command(query)
    output.append(repr(results))

    """
    Результатом client.command(query) является многострочная строка, поэтому она в основном полезна для отладки.
    
    Существуют и другие методы, которые возвращают более очевидные структуры данных, такие как список кортежей, а также фрейм данных Pandas и так далее.
    """



    return {"foo": "<br />".join(output)}