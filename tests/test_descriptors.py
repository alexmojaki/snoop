from io import StringIO

import pytest

from snoop import Config


@pytest.mark.parametrize("descriptor", [classmethod, staticmethod])
@pytest.mark.parametrize("decorator_args", [False, True])
def test_snoop_above_descriptor(descriptor, decorator_args):
    out = StringIO()
    snoop = Config(out=out, color=False).snoop
    decorator = snoop(depth=1) if decorator_args else snoop

    def method(*args):
        return "result"

    class Test:
        wrapped = decorator(descriptor(method))

    assert isinstance(Test.__dict__["wrapped"], descriptor)
    assert Test.wrapped() == "result"
    assert Test().wrapped() == "result"
    assert ".method in File" in out.getvalue()
