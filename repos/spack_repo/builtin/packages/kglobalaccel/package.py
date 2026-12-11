# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Kglobalaccel(CMakePackage):
    """KDE frameworks APIs for global workspace shortcuts."""

    homepage = "https://api.kde.org/kglobalaccel-index.html"
    url = "https://download.kde.org/stable/frameworks/6.32/kglobalaccel-6.32.0.tar.xz"

    license("LGPL-2.0-or-later")

    version("6.32.0", sha256="d5ad10eb041ef8f46074bb1df4cf3475888421d849bc667a7afc6c5bf8cc1640")

    variant("x11", default=True, when="platform=linux", description="Build with X11 support")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cmake@3.30:", type="build")
    depends_on("extra-cmake-modules@6.32:", type="build")
    depends_on("qt-base@6.10:+dbus+gui+widgets")
    depends_on("qt-tools@6.10:+linguist", type="build")

    def url_for_version(self, version):
        series = version.up_to(2)
        return f"https://download.kde.org/stable/frameworks/{series}/kglobalaccel-{version}.tar.xz"

    def cmake_args(self):
        return [
            self.define("KDE_INSTALL_LIBDIR", "lib"),
            self.define("BUILD_TESTING", self.run_tests),
            self.define("WITH_X11", "+x11" in self.spec),
        ]
