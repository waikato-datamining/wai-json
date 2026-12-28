from typing import Optional

from ...schema import TRIVIALLY_SUCCEED_SCHEMA
from .._typing import PropertyValueType, Absent, OptionallyPresent
from ._RawProperty import RawProperty


class AnyProperty(RawProperty):
    """
    Configuration property which accepts any valid JSON value.
    """
    def __init__(self,
                 name: Optional[str] = None,
                 *,
                 optional: bool = False,
                 default: OptionallyPresent[PropertyValueType] = Absent):
        super().__init__(
            name,
            schema=TRIVIALLY_SUCCEED_SCHEMA,
            optional=optional,
            default=default
        )
