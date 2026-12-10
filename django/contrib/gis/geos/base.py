# SPDX-License-Identifier: BSD-3-Clause
from django.contrib.gis.geos.error import GEOSException
from django.contrib.gis.ptr import CPointerBase


class GEOSBase(CPointerBase):
    null_ptr_exception_class = GEOSException
