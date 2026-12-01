# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import json

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Ldc(CMakePackage):
    """The LDC project aims to provide a portable D programming language
    compiler with modern optimization and code generation capabilities.

    LDC is fully Open Source; the parts of the code not taken/adapted from
    other projects are BSD-licensed (see the LICENSE file for details).

    Consult the D wiki for further information: https://wiki.dlang.org/LDC
    """

    homepage = "https://dlang.org/"
    url = "https://github.com/ldc-developers/ldc/releases/download/v1.3.0/ldc-1.3.0-src.tar.gz"

    license("BSD-3-Clause AND BSL-1.0 AND ( Artistic-1.0 OR GPL-2.0-or-later ) AND NCSA AND MIT")

    version("1.43.0", sha256="d655aad0daf0ce9a17b2ffffb947bb79ec6968bc7fb88bc918316dbe78c616e7")
    version("1.3.0", sha256="efe31a639bcb44e1f5b752da21713376d9410a01279fecc8aab8572065a3050b")

    variant("shared", default=True, description="Build runtime and tooling as shared libs")

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated

    depends_on("llvm@3.9:")
    depends_on("zlib-api")
    depends_on("libconfig")
    depends_on("curl")
    depends_on("libedit")
    depends_on("binutils", type=("build", "link", "run"))
    depends_on("ldc-bootstrap@=0.17.4", type=("build", "link"), when="@:1.3")
    with when("@1.43:"):
        depends_on("cmake@3.16:", type="build")
        depends_on("llvm@18:22")
        depends_on("ldc-bootstrap@1.43:", type="build")

    def cmake_args(self):
        ldmd2 = self.spec["ldc-bootstrap"].prefix.bin.ldmd2

        args = [
            "-DD_COMPILER:STRING={0}".format(ldmd2),
            "-DBUILD_SHARED_LIBS:BOOL={0}".format(
                "ON" if self.spec.satisfies("+shared") else "OFF"
            ),
            "-DLDC_INSTALL_LTOPLUGIN:BOOL=ON",
            "-DLDC_BUILD_WITH_LTO:BOOL=OFF",
        ]

        if self.spec.satisfies("@1.43:"):
            llvm = self.spec["llvm"].package
            args.append(f"-DLLVM_ROOT_DIR:PATH={llvm.prefix}")
            args.append("-DPHOBOS_SYSTEM_ZLIB:BOOL=ON")
            if self.spec.satisfies("platform=linux"):
                triple = llvm.llvm_config("--host-target").strip()
                args.append(f"-DD_COMPILER_FLAGS:STRING=-mtriple={triple}")

        return args

    @run_after("install", when="@1.43: platform=linux")
    def add_system_zlib_to_conf(self):
        # The driver passes -lz when linking Phobos, even for programs using its shared library.
        triple = self.spec["llvm"].package.llvm_config("--host-target").strip()
        directories = self.spec["zlib-api"].libs.directories
        lib_dirs = ", ".join(json.dumps(directory) for directory in directories)
        rpath_flags = ", ".join(json.dumps(f"-L-rpath={directory}") for directory in directories)

        config = join_path(self.prefix.etc, "ldc2.conf", "70-spack-system-zlib.conf")
        with open(config, "w", encoding="utf-8") as stream:
            stream.write(f'"^{triple}$":\n{{\n')
            stream.write(f"    lib-dirs ~= [{lib_dirs}];\n")
            stream.write(f"    switches ~= [{rpath_flags}];\n")
            stream.write("};\n")

    @run_after("install", when="@:1.3")
    def add_rpath_to_conf(self):
        # Here we modify the configuration file for ldc2 to inject flags
        # that will rpath the standard library location

        config_file = join_path(self.prefix.etc, "ldc2.conf")

        search_for = r"switches = \["
        substitute_with = "switches = [\n" + '        "-L-rpath={0}",'.format(self.prefix.lib)

        filter_file(search_for, substitute_with, config_file)
