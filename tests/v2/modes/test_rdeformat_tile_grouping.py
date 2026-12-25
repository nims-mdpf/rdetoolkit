"""RDEFormat archive members are grouped into tiles by directory name only.

EP table:

| Partition | Expected | Test ID |
| --- | --- | --- |
| POSIX and Windows unpack directories | same tile per numbered directory | TC-RTG-EP-001 |
| four-digit directory above the project | not a tile number | TC-RTG-EP-002 |

BV table:

| Boundary | Expected | Test ID |
| --- | --- | --- |
| three / four / five digit directory names | only four digits number a tile | TC-RTG-BV-001 |
| four-digit file name | ignored | TC-RTG-BV-001 |
| nested four-digit directories | outermost directory wins | TC-RTG-BV-002 |
"""

from __future__ import annotations

import zipfile
from pathlib import Path, PurePath, PurePosixPath, PureWindowsPath

import pytest

from rdetoolkit.impl.input_controller import RDEFormatChecker


@pytest.mark.parametrize(
    "unpacked",
    [
        PurePosixPath("data/temp"),
        PurePosixPath("/srv/2026/project/data/temp"),
        PureWindowsPath("data/temp"),
        PureWindowsPath(r"D:\2026\project\data\temp"),
    ],
    ids=["posix-relative", "posix-numbered-ancestor", "windows-relative", "windows-numbered-ancestor"],
)
def test_numbered_directories_make_tiles_on_every_platform__tc_rtg_ep_001(unpacked: PurePath) -> None:
    """TC-RTG-EP-001: the separator and the project's location do not change the tiles."""
    # Given: the unpacked members of a three-tile archive, in either path flavour
    root = unpacked / "raw" / "m0.txt"
    first = unpacked / "divided" / "0001" / "raw" / "m1.txt"
    second = unpacked / "0002" / "raw" / "m2.txt"
    # When: grouping them
    groups = RDEFormatChecker(unpacked)._get_rawfiles([second, root, first])  # type: ignore[arg-type,list-item]
    # Then: each numbered directory is its own tile, in numeric order
    assert groups == [(root,), (first,), (second,)]


@pytest.mark.parametrize(
    ("member", "tile"),
    [("123/a.txt", 0), ("1234/a.txt", 1234), ("12345/a.txt", 0), ("raw/1234", 0)],
)
def test_only_four_digit_directories_number_a_tile__tc_rtg_bv_001(member: str, tile: int) -> None:
    """TC-RTG-BV-001: digit count and file names follow the v1 rule."""
    # Given: a tile-0 anchor and one member whose tile is under test
    unpacked = PurePosixPath("data/temp")
    anchor, path = unpacked / "raw/anchor.txt", unpacked / member
    # When: grouping them
    groups = RDEFormatChecker(unpacked)._get_rawfiles([anchor, path])  # type: ignore[arg-type,list-item]
    # Then: the member shares tile 0 unless a four-digit directory numbers it
    assert groups == ([(anchor, path)] if tile == 0 else [(anchor,), (path,)])


def test_outermost_numbered_directory_wins__tc_rtg_bv_002() -> None:
    """TC-RTG-BV-002: a nested four-digit directory stays in its enclosing tile."""
    # Given: two members of tile 1, one of them below a nested four-digit directory
    unpacked = PurePosixPath("data/temp")
    anchor = unpacked / "raw/anchor.txt"
    peer, nested = unpacked / "0001/raw/peer.txt", unpacked / "0001/raw/2026/a.txt"
    # When: grouping them
    groups = RDEFormatChecker(unpacked)._get_rawfiles([anchor, peer, nested])  # type: ignore[arg-type,list-item]
    # Then: both share tile 1 instead of the nested one starting tile 2026
    assert groups == [(anchor,), (peer, nested)]


def test_project_below_a_numbered_directory_keeps_its_tiles__tc_rtg_ep_002(tmp_path: Path) -> None:
    """TC-RTG-EP-002: parsing a real archive below ``2026/`` still yields two tiles."""
    # Given: a two-tile archive in a project whose parent directory looks like a tile number
    data = tmp_path / "2026" / "project" / "data"
    inputdata, unpacked = data / "inputdata", data / "temp"
    inputdata.mkdir(parents=True)
    unpacked.mkdir()
    with zipfile.ZipFile(inputdata / "tiles.zip", "w") as archive:
        archive.writestr("0000/raw/m0.txt", "2.5")
        archive.writestr("0001/raw/m1.txt", "4.0")
    # When: the checker unpacks and groups it
    groups, _ = RDEFormatChecker(unpacked).parse(inputdata)
    # Then: the archive's own directories decide the tiles
    assert groups == [(unpacked / "0000/raw/m0.txt",), (unpacked / "0001/raw/m1.txt",)]
