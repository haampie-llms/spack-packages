# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class MinizipNg(CMakePackage):
    """Fork of the zlib minizip library for creating and extracting zip archives."""

    homepage = "https://github.com/zlib-ng/minizip-ng"
    url = "https://github.com/zlib-ng/minizip-ng/archive/refs/tags/4.2.2.tar.gz"

    license("Zlib")

    version("4.2.2", sha256="71af7b9799856d8b03619df3949e9c1be9703f8de0795af71399ba283cb27aac")

    variant("shared", default=True, description="Build shared libraries")

    depends_on("c", type="build")
    depends_on("cmake@3.13:", type="build")
    depends_on("zlib-api")

    def cmake_args(self):
        return [
            self.define_from_variant("BUILD_SHARED_LIBS", "shared"),
            self.define("MZ_COMPAT", False),
            self.define("MZ_ZLIB", True),
            self.define("MZ_ZLIB_FLAVOR", "zlib"),
            self.define("MZ_BZIP2", False),
            self.define("MZ_LZMA", False),
            self.define("MZ_ZSTD", False),
            self.define("MZ_PPMD", False),
            self.define("MZ_OPENSSL", False),
            self.define("MZ_LIBBSD", False),
            self.define("MZ_ICONV", False),
            self.define("MZ_FETCH_LIBS", False),
            self.define("MZ_BUILD_TESTS", False),
        ]
