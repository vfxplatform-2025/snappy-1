# -*- coding: utf-8 -*-

import os
import sys
import shutil
import subprocess

def run_cmd(cmd, cwd=None, env=None):
    print(f"[RUN] {cmd}")
    subprocess.run(cmd, cwd=cwd, shell=True, check=True, env=env or os.environ)

def clean_build_dir(build_path):
    if os.path.exists(build_path):
        print(f"🧹 Cleaning build directory (preserve *.rxt): {build_path}")
        for item in os.listdir(build_path):
            if item.endswith(".rxt"):
                print(f"🔒 Preserving marker: {item}")
                continue
            path = os.path.join(build_path, item)
            if os.path.isdir(path):
                shutil.rmtree(path)
            else:
                os.remove(path)
    else:
        os.makedirs(build_path, exist_ok=True)

def clean_install_dir(install_path):
    if os.path.exists(install_path):
        print(f"🧹 Removing install directory: {install_path}")
        shutil.rmtree(install_path)

def ensure_source(version, source_path):
    src_dir = os.path.join(source_path, "source", f"snappy-{version}")
    if not os.path.isdir(src_dir):
        print(f"🔁 Source missing: {src_dir}, running get_source.sh")
        run_cmd("bash get_source.sh", cwd=source_path)
    else:
        print(f"✅ Source present: {src_dir}")
    return src_dir

def copy_package_py(source_path, install_path):
    src = os.path.join(source_path, "package.py")
    dst = os.path.join(install_path, "package.py")
    if os.path.isfile(src):
        print(f"📄 Copying package.py → {dst}")
        shutil.copy(src, dst)

def generate_pkg_config(install_path, version):
    pc_dir = os.path.join(install_path, "lib64", "pkgconfig")
    os.makedirs(pc_dir, exist_ok=True)
    pc_path = os.path.join(pc_dir, "snappy.pc")
    content = f"""prefix={install_path}
exec_prefix=${{prefix}}
libdir=${{exec_prefix}}/lib64
includedir=${{prefix}}/include

Name: snappy
Description: Fast compressor/decompressor
Version: {version}
Libs: -L${{libdir}} -lsnappy
Cflags: -I${{includedir}}
"""
    with open(pc_path, "w") as f:
        f.write(content)
    print(f"📦 Generated pkg-config file → {pc_path}")

def build(source_path, build_path, install_path, targets):
    version = os.environ.get("REZ_BUILD_PROJECT_VERSION", "1.1.10")
    src_dir = ensure_source(version, source_path)

    # 1) 빌드 디렉토리 정리 (.rxt 보존)
    clean_build_dir(build_path)
    os.makedirs(build_path, exist_ok=True)

    # 2) install override 시 전용 경로 & 클린업
    if "install" in targets:
        install_path = f"/core/Linux/APPZ/packages/snappy/{version}"
        clean_install_dir(install_path)

    # 3) CMake configure & build
    cmake_flags = (
        f"-DCMAKE_INSTALL_PREFIX={install_path} "
        "-DCMAKE_BUILD_TYPE=Release "
        "-DSNAPPY_BUILD_TESTS=OFF "
        "-DSNAPPY_BUILD_BENCHMARKS=OFF"
    )
    run_cmd(f"cmake {cmake_flags} {src_dir}", cwd=build_path)
    run_cmd("make -j$(nproc)", cwd=build_path)

    # 4) install 단계
    if "install" in targets:
        run_cmd("make install", cwd=build_path)
        generate_pkg_config(install_path, version)
        copy_package_py(source_path, install_path)

    print("✅ Snappy build completed.")

if __name__ == "__main__":
    build(
        source_path  = os.environ["REZ_BUILD_SOURCE_PATH"],
        build_path   = os.environ["REZ_BUILD_PATH"],
        install_path = os.environ["REZ_BUILD_INSTALL_PATH"],
        targets      = sys.argv[1:]
    )

