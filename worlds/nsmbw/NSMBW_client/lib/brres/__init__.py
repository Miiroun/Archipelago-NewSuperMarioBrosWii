

from typing import List


def bytes_to_int(byte : bytes, signed=False) -> int:
    assert byte is not None
    return int.from_bytes(byte, byteorder='big', signed=signed)

def int_to_bytes(num : int, width, signed=False) -> bytes:
    return int.to_bytes(num, width, byteorder='big', signed=signed)

from pathlib import Path

Num_of_sections = {
    "CHR0-3" : 1
}


class section:
    def __init__(self):
        pass

    def read_header(self, f):
        magic = f.read(4)
        length = f.read(4)
        version = f.read(4)
        offset = f.read(4)
        tmp = f"{magic}-{version}"
        assert tmp in Num_of_sections, f"{tmp} not in num of sections"
        N = Num_of_sections[tmp]
        for _ in range(N):
            f.read(4) # N section offsets. N is implied in the version number (offset 0x08).  
        name = f.read(4)

class brres:
    sections : List[bytes]

    def __init__(self, sections : List[bytes] = []):
        self.sections = sections

    def read_header(self, f):
        file_magic = f.read(4)
        byte_order_mark = f.read(2)
        padding = f.read(2)
        file_length = f.read(4)
        offset_root_section = f.read(2)
        number_of_sections = f.read(2)

        assert file_magic == "bres".encode("ascii"), f"{file_magic}"
        assert byte_order_mark == b'\xfe\xff', f"{byte_order_mark}"
        
        f.seek(bytes_to_int(offset_root_section))

    def read_root(self, f):
        section_magic = f.read(4)
        legnth_of_section = f.read(4)

        assert section_magic == "root".encode("ascii"), f"{section_magic}"
        int_legnth_of_section = bytes_to_int(legnth_of_section)

        #poininters_files_filenames = f.read(int_legnth_of_section)
        #print(f"poininters_files_filenames {bytes_to_int(poininters_files_filenames)  :x}")

    def read_index_group(self, f):
        length = f.read(4)
        numer_in_group = bytes_to_int(f.read(4))
        print(f"number {numer_in_group}, length {bytes_to_int(length)}")


        for i in range(numer_in_group):
            entryID = f.read(2)
            flag = f.read(2)
            left_infex = f.read(2)
            right_index = f.read(2)
            name_pointer = f.read(4)
            data_pointer = f.read(4)
            print(f"name_pointer {name_pointer}")
            print(f"data_pointer {data_pointer}")

        return numer_in_group


    @classmethod
    def read_brres(cls,_path):
        _path = Path(_path)
        assert _path.exists()

        _brres = cls()


        with _path.open("rb") as f:
            _brres.read_header(f)

            _brres.read_root(f)

            numer_in_group = _brres.read_index_group(f)
            for _ in range(numer_in_group):
                _brres.read_index_group(f)



        print(f"Successfully read {_path}")
        return _brres


    def write_brres(self, _path):
        _path = Path(_path)
        with _path.open("wb") as f:
            f.write("bres".encode("ascii"))
            f.write(b'\0xFE\xFF')
        print(f"Wrote successfully to {_path}")


folder = rf"C:"
archive = brres.read_brres(rf"{folder}/bgA_000A.brres")

archive.write_brres(rf"{folder}/CAHNGED_bgA_000A.brres")

archive = brres.read_brres(rf"{folder}/bgA_3F02.brres")

archive = brres.read_brres(rf"{folder}/bgA_0402.brres")