# SPDX-License-Identifier: BSD-3-Clause
from django.dispatch import Signal

user_logged_in = Signal()
user_login_failed = Signal()
user_logged_out = Signal()
