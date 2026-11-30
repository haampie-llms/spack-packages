# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)
import os

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Libid3tag(AutotoolsPackage, CMakePackage):
    """library for id3 tagging"""

    homepage = "https://codeberg.org/tenacityteam/libid3tag"
    url = "ftp://ftp.mars.org/pub/mpeg/libid3tag-0.15.1b.tar.gz"

    maintainers("TheQueasle")

    license("GPL-2.0-or-later")

    version(
        "0.16.4",
        sha256="8b6bc96016f6ab3a52b753349ed442e15181de9db1df01884f829e3d4f3d1e78",
        url="https://codeberg.org/tenacityteam/libid3tag/releases/download/0.16.4/id3tag-0.16.4-source.tar.gz",
    )
    version("0.15.1b", sha256="63da4f6e7997278f8a3fef4c6a372d342f705051d1eeb6a46a86b03610e26151")

    build_system(
        conditional("cmake", when="@0.16:"),
        conditional("autotools", when="@:0.15"),
        default="cmake",
    )

    depends_on("c", type="build")  # generated

    depends_on("cmake@3.19:", type="build", when="@0.16.4: build_system=cmake")
    depends_on("zlib-api")
    depends_on("gperf", type="build")

    # source: https://git.archlinux.org/svntogit/packages.git/tree/trunk/10_utf16.diff?h=packages/libid3tag
    patch("10_utf16.diff", when="@:0.15")
    # source: https://git.archlinux.org/svntogit/packages.git/tree/trunk/11_unknown_encoding.diff?h=packages/libid3tag
    patch("11_unknown_encoding.dif", when="@:0.15")
    # source: https://git.archlinux.org/svntogit/packages.git/tree/trunk/CVE-2008-2109.patch?h=packages/libid3tag
    patch("CVE-2008-2109.patch", level=0, when="@:0.15")
    # source: https://git.archlinux.org/svntogit/packages.git/tree/trunk/libid3tag-gperf.patch?h=packages/libid3tag
    patch("libid3tag-gperf.patch", when="@:0.15 ^gperf@3.1:")

    @run_before("configure", when="build_system=autotools")
    def preclean(self):
        """
        Remove compat.c and frametype.c in order to regenerate from gperf
        sources
        """
        os.remove("compat.c")
        os.remove("frametype.c")
