# -*- coding: utf-8 -*-

"""
	A serial module for accessing data from a vehicles OBD-II port

	For more documentation, visit:
	http://aman-sharma-thisproject.readthedocs.org/en/latest/
"""

########################################################################
#                                                                      #
# Aman Sharma thisproject: A python OBD-II serial module               #
#                                                                      #
# Copyright 2023 Aman Sharma                                           #
#                                                                      #
########################################################################
#                                                                      #
# __init__.py                                                          #
#                                                                      #
# This file is part of Aman Sharma thisproject                         #
#                                                                      #
# Aman Sharma thisproject is free software: you can redistribute it and/or modify   #
# it under the terms of the GNU General Public License as published by #
# the Free Software Foundation, either version 2 of the License, or    #
# (at your option) any later version.                                  #
#                                                                      #
# Aman Sharma thisproject is distributed in the hope that it will be useful,        #
# but WITHOUT ANY WARRANTY; without even the implied warranty of       #
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the        #
# GNU General Public License for more details.                         #
#                                                                      #
# You should have received a copy of the GNU General Public License    #
# along with Aman Sharma thisproject.  If not, see <http://www.gnu.org/licenses/>.  #
#                                                                      #
########################################################################

from .__version__ import __version__
from .obd import OBD
from .asynchronous import Async
from .commands import commands
from .OBDCommand import OBDCommand
from .OBDResponse import OBDResponse
from .protocols import ECU
from .utils import scan_serial, OBDStatus
from .UnitsAndScaling import Unit

import logging

logger = logging.getLogger(__name__)
logger.setLevel(logging.WARNING)

console_handler = logging.StreamHandler()  # sends output to stderr
console_handler.setFormatter(logging.Formatter("[%(name)s] %(message)s"))
logger.addHandler(console_handler)
