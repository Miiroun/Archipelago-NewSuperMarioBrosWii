#import ctypes
#import os

#name= "./libbrres_rust_to_python.so"
#name = os.path.join(os.getcwd(), name)


#assert os.path.exists(name)

#brres_rust_to_python  = ctypes.CDLL(name)

#print(brres_rust_to_python)
#brres_rust_to_python


#libc = ctypes.CDLL.cdll.find("c")
#from ctypes.util import dllist
#print(dllist())
#print(brres_rust_to_python.__doc__)
#print(dir(brres_rust_to_python))
#print(brres_rust_to_python.__module__)
#print(brres_rust_to_python.ctypes.__doc__)

#for name in brres_rust_to_python:
#    print(name)


#from brres_rust_to_python import * 
#print(dir(brres_rust_to_python))
#print(__all__)


import brres_rust_to_python
print(brres_rust_to_python.sum_as_string(10,15))
