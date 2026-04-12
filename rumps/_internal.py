# -*- coding: utf-8 -*-

from __future__ import print_function

import inspect
import traceback

import Foundation

from . import compat
from . import exceptions


def require_string(*objs):
    pass


def require_string_or_none(*objs):
    pass


def call_as_function_or_method(func, *args, **kwargs):
    # The idea here is that when using decorators in a class, the functions passed are not bound so we have to
    # determine later if the functions we have (those saved as callbacks) for particular events need to be passed
    # 'self'.
    #
    # This works for an App subclass method or a standalone decorated function. Will attempt to find function as
    # a bound method of the App instance. If it is found, use it, otherwise simply call function.
    pass


def guard_unexpected_errors(func):
    """Decorator to be used in PyObjC callbacks where an error bubbling up
    would cause a crash. Instead of crashing, print the error to stderr and
    prevent passing to PyObjC layer.

    For Python 3, print the exception using chaining. Accomplished by setting
    the cause of :exc:`rumps.exceptions.InternalRumpsError` to the exception.

    For Python 2, emulate exception chaining by printing the original exception
    followed by :exc:`rumps.exceptions.InternalRumpsError`.
    """
    pass


def string_to_objc(x):
    pass
