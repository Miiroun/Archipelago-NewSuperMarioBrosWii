import os.path
import shutil
import subprocess
from pathlib import Path
from typing import Callable, Any, DefaultDict
import operator
import Utils

RegionNames = {
    "SMNE01" : "US",
    "SMNP01" : "EU",
}


def bytes_to_int(byte : bytes, signed=False) -> int:
    assert byte is not None
    return int.from_bytes(byte, byteorder='big', signed=signed)

def int_to_bytes(num : int, width, signed=False) -> bytes:
    return int.to_bytes(num, width, byteorder='big', signed=signed)

def operand_bytes(operatorn : Callable[..., bool], byte1 : bytes, byte2 : bytes) -> bytes:
    max_len = max(len(byte1), len(byte2))
    int1 = bytes_to_int(byte1)
    int2 = bytes_to_int(byte2)
    int_op = operatorn(int1, int2)
    byte_op = int_to_bytes(int_op, max_len)
    return byte_op

def and_bytes(byte1 : bytes, byte2 : bytes) -> bytes:
    return operand_bytes(operator.and_, byte1, byte2)

def or_bytes(byte1 : bytes, byte2 : bytes) -> bytes:
    return operand_bytes(operator.or_, byte1, byte2)

def xor_bytes(byte1 : bytes, byte2 : bytes) -> bytes:
    return operand_bytes(operator.xor, byte1, byte2)

def map_nd(list_obj : list, func : Callable) -> list:
    new_list = list_obj.copy()
    for i in range(len(list_obj)):
        if type(list_obj[i]) == list:
            new_list[i] = map_nd(list_obj[i], func)
        else:
            new_list[i] = func(list_obj[i])
    return new_list

def map_dict(my_dictionary : dict, f : Callable) -> dict:
    return dict([(k, f(v)) for (k, v) in my_dictionary.items()])

def cast_object_to_type(_object, _type) -> Any:
    match _type:
        case bool():
            return bool(_object)
        case int():
            return int(_object)
        case float():
            return float(_object)
        case str():
            return str(_object)
        case list():
            return list(_object)
        case set():
            return set(_object)
        case dict():
            return dict(_object)
        case _:
            raise TypeError(f"Type {type(_object)} of object {_object} is not supported")

def is_flatpak_installed():
    assert Utils.is_linux, "Linux needs to be selected to detect flatpak"
    if shutil.which("flatpak"):
        result = subprocess.run([
            "flatpak",
            "info",
            "org.DolphinEmu.dolphin-emu",
            ],
            env=Utils.env_cleared_lib_path(),
        )
        if result.returncode == 0:
            #print(f"Flatpak Dolphin Tool Installation detected")
            return True

    #print(f"Flatpak Dolphin Tool Installation NOT detected")
    return False

def rm_game_extract():
    from .Common import nsmbw_settings
    nsmbw_dir = Path(Utils.get_settings()[nsmbw_settings].temporary_directory)
    if nsmbw_dir.exists():
        shutil.rmtree(nsmbw_dir)

def rm_tmp():
    import os
    from .Common import nsmbw_settings

    rm_game_extract()


    Riivolution = Path(Utils.get_settings()[nsmbw_settings].dolphin_riivolution_folder)

    Riivolution.mkdir(parents=True, exist_ok=True)
    files = os.listdir(Riivolution)
    for file in files:
        if file.startswith("nsmbw_ap_"):
            shutil.rmtree(Riivolution / file)


    (Riivolution  / "riivolution").mkdir(parents=True, exist_ok=True)
    files = os.listdir(Riivolution / "riivolution")
    for file in files:
        if file.startswith("nsmbw_ap_"):
            os.remove(Riivolution / "riivolution" / file)


def read_manifest():
    import zipfile
    import json

    text : str
    if is_nsmbwapworld_frozen():
        with (zipfile.ZipFile(Path(__file__).parent.parent) as zf):
            apnsmbw_file = zipfile.Path(zf) / "nsmbw" / "archipelago.json"
            text = apnsmbw_file.read_text(encoding='UTF-8')
    else:
        apnsmbw_file: Path = Path(__file__).parent.parent
        with (apnsmbw_file / "nsmbw" / "archipelago.json").open( "r", encoding="UTF-8") as f:
            text = f.read()
    manifest = json.loads(text)
    return manifest


def is_nsmbwapworld_frozen() -> bool:
    if Utils.is_frozen():
        return True
    else:
        if os.path.basename(__file__) == "Utils.py":
            return False
        else:

            return True

def DEBUG_MODE() -> bool:
    from .Common import nsmbw_settings
    try:
        DEBUG_MODE = Utils.get_settings()[nsmbw_settings].debug_mode
    except Exception as e:
        #logger.info(str(e))
        DEBUG_MODE = False
    return DEBUG_MODE

def size_of_folder(folder : Path) -> int:
    if not folder.exists():
        return 0
    size = 0
    for file in os.scandir(folder):
        size += os.path.getsize(file)

    return size