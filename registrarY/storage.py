import ctypes
from json import dumps

engine = ctypes.CDLL("./registrarY/engine/engine.dll")  # use libengine.so on Linux
engine.dump_database.argtypes = [ctypes.c_char_p, ctypes.c_char_p]
engine.dump_database.restype = ctypes.c_int

def dump_database(database, database_name):
    data = dumps(database).encode("utf-8")
    name = database_name.encode("utf-8")
    return engine.dump_database(name, data)
