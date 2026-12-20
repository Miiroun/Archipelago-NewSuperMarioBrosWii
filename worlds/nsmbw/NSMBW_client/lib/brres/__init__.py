import brres_rust_to_python
import os
print(brres_rust_to_python.__all__)


def read_brres(file_path : str) -> brres_rust_to_python.PythonArchive:
    assert file_path != ""
    abs_path = os.path.abspath(file_path)
    assert os.path.exists(abs_path)
    file_name = os.path.basename(abs_path)
    archive = brres_rust_to_python.read_archive(file_name, abs_path)
    return archive

def write_brres(archive : brres_rust_to_python.PythonArchive):
    brres_rust_to_python.compress_archive(archive)

archive = read_brres("")

write_brres(archive)

