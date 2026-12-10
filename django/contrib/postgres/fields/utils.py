# SPDX-License-Identifier: BSD-3-Clause
class AttributeSetter:
    def __init__(self, name, value):
        setattr(self, name, value)
