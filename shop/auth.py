from functools import wraps

from flask import abort, session


def signed_in(view):
    @wraps(view)
    def inner(*args, **kwargs):
        if "customer_id" not in session:
            abort(401)
        return view(*args, **kwargs)

    return inner
