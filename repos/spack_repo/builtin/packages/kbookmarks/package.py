# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Kbookmarks(CMakePackage):
    """KDE Frameworks library for accessing and editing XBEL bookmarks."""

    homepage = "https://invent.kde.org/frameworks/kbookmarks"
    url = "https://download.kde.org/stable/frameworks/6.32/kbookmarks-6.32.0.tar.xz"

    license("LGPL-2.0-only AND LGPL-2.0-or-later")

    version("6.32.0", sha256="a796db0d6f91bd8795ef3319f85f75074d76be315119335c339cf37c1552a472")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cmake@3.30:", type="build")
    depends_on("extra-cmake-modules@6.32:", type="build")
    depends_on("qt-tools@6.10: +linguist", type="build")
    depends_on("qt-base@6.10: +gui +widgets")
    depends_on("kconfig@6.32:")
    depends_on("kcoreaddons@6.32:")
    depends_on("kwidgetsaddons@6.32:")

    def url_for_version(self, version):
        series = version.up_to(2)
        return f"https://download.kde.org/stable/frameworks/{series}/kbookmarks-{version}.tar.xz"

    def cmake_args(self):
        return [
            self.define("KDE_INSTALL_LIBDIR", "lib"),
            self.define("BUILD_TESTING", self.run_tests),
        ]
