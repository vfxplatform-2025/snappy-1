# -*- coding: utf-8 -*-
name        = "snappy"
version     = "1.1.10"
authors     = ["Google"]
description = "A fast compressor/decompressor by Google"

build_requires = [
    "gcc-11.5.0",
    "cmake-3.26.5"
]
requires = []

build_command = 'python {root}/rezbuild.py install'

def commands():
    env.PATH.prepend("{root}/bin")
    env.LD_LIBRARY_PATH.prepend("{root}/lib64")
    env.PKG_CONFIG_PATH.prepend("{root}/lib64/pkgconfig")

