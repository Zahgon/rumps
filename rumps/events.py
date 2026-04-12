# -*- coding: utf-8 -*-

import traceback

from . import _internal


class EventEmitter(object):
    def __init__(self, name):
        self.name = name
        self.callbacks = set()
        self._executor = _internal.call_as_function_or_method

    def register(self, func):
        pass

    def unregister(self, func):
        pass

    def emit(self, *args, **kwargs):
        #print('EventEmitter("%s").emit called' % self.name)
        pass

    __call__ = register


before_start = EventEmitter('before_start')
on_notification = EventEmitter('on_notification')
on_sleep = EventEmitter('on_sleep')
on_wake = EventEmitter('on_wake')
before_quit = EventEmitter('before_quit')
