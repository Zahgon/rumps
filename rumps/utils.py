# -*- coding: utf-8 -*-

"""
rumps.utils
~~~~~~~~~~~

Generic container classes and utility functions.

:copyright: (c) 2020 by Jared Suttles
:license: BSD-3-Clause, see LICENSE for details.
"""

from .packages.ordereddict import OrderedDict as _OrderedDict


# ListDict: OrderedDict subclass with insertion methods for modifying the order of the linked list in O(1) time
# https://gist.github.com/jaredks/6276032
class ListDict(_OrderedDict):
    def __insertion(self, link_prev, key_value):
        pass

    def insert_after(self, existing_key, key_value):
        pass

    def insert_before(self, existing_key, key_value):
        pass
