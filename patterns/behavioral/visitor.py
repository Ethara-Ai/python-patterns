"""
http://peter-hoffmann.com/2010/extrinsic-visitor-pattern-python-inheritance.html

*TL;DR
Separates an algorithm from an object structure on which it operates.

An interesting recipe could be found in
Brian Jones, David Beazley "Python Cookbook" (2013):
- "8.21. Implementing the Visitor Pattern"
- "8.22. Implementing the Visitor Pattern Without Recursion"

*Examples in Python ecosystem:
- Python's ast.NodeVisitor: https://github.com/python/cpython/blob/master/Lib/ast.py#L250
which is then being used e.g. in tools like `pyflakes`.
- `Black` formatter tool implements it's own: https://github.com/ambv/black/blob/master/black.py#L718
"""
from typing import Union


class Node:
    pass


class A(Node):
    pass


class B(Node):
    pass


class C(A, B):
    pass


class Visitor:
    def visit(self, node: Union[A, C, B], *args, **kwargs) -> None:
        pass

    def generic_visit(self, node: A, *args, **kwargs) -> None:
        pass

    def visit_B(self, node: Union[C, B], *args, **kwargs) -> None:
        pass


def main():
    """
    >>> a, b, c = A(), B(), C()
    >>> visitor = Visitor()

    >>> visitor.visit(a)
    'generic_visit A'

    >>> visitor.visit(b)
    'visit_B B'

    >>> visitor.visit(c)
    'visit_B C'
    """


if __name__ == "__main__":
    import doctest

    doctest.testmod()
