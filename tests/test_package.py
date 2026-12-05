from pathlib import Path

import spacetime_lab


def test_package_is_imported_from_src():
    # The import fails if the package is not installed where pytest runs; the
    # assert fails if what is installed is a copy rather than the editable
    # link to src/, in which case edits to src/ would not be seen.
    package_folder = Path(spacetime_lab.__file__).parent
    assert package_folder.parent.name == "src"
