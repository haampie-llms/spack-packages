# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class PlasmaWaylandProtocols(CMakePackage):
    """Wayland protocol extensions used by KDE Plasma."""

    homepage = "https://invent.kde.org/libraries/plasma-wayland-protocols"
    url = "https://download.kde.org/stable/plasma-wayland-protocols/plasma-wayland-protocols-1.23.0.tar.xz"

    license("BSD-3-Clause AND LGPL-2.1-or-later AND MIT AND MIT-CMU")

    version("1.23.0", sha256="16c5ad917bde2ed795942dacba76654819ddc6a1566842325ef34e0b553ef138")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cmake@3.16:", type="build")
    depends_on("extra-cmake-modules@6:", type="build")
    depends_on("qt-base@6:", type="build")
    depends_on("pkgconfig", type="test")
    depends_on("wayland", type="test")

    def cmake_args(self):
        return [self.define("BUILD_TESTING", self.run_tests)]
