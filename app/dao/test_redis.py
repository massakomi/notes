

def test_redis_all(r):

    r.incr('foo', 1)
    return {"foo": r.get('foo'),}