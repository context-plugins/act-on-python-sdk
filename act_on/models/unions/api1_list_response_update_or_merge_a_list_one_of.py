from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..input_file_missing import InputFileMissing, InputFileMissingDict
from ..invalid_list_in_mergespec import InvalidListInMergespec, InvalidListInMergespecDict
from ..invalid_list_in_parameter import InvalidListInParameter, InvalidListInParameterDict
from ..missing_column import MissingColumn, MissingColumnDict

Api1ListResponseUpdateOrMergeAListOneOf: TypeAlias = Annotated[
    InvalidListInParameter | InvalidListInMergespec | MissingColumn | InputFileMissing | Unknown,
    Field(union_mode="left_to_right"),
]

Api1ListResponseUpdateOrMergeAListOneOfDict: TypeAlias = (
    InvalidListInParameterDict | InvalidListInMergespecDict | MissingColumnDict | InputFileMissingDict
)
