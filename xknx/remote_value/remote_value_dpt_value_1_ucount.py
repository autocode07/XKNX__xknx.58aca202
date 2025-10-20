"""
Module for managing a DTP 5010 remote value.

DPT 5.010.
"""
from xknx.dpt import DPTArray, DPTValue1Ucount

from .remote_value import RemoteValue


class RemoteValueDptValue1Ucount(RemoteValue):
    """Abstraction for remote value of KNX DPT 5.010."""

    def payload_valid(self, payload):
        """Test if telegram payload may be parsed."""
        """TODO: Implement this function"""
        pass

    def to_knx(self, value):
        """Convert value to payload."""
        """TODO: Implement this function"""
        pass

    def from_knx(self, payload):
        """Convert current payload to value."""
        """TODO: Implement this function"""
        pass
