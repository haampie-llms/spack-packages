# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Kservice(CMakePackage):
    """KDE Frameworks library for discovering services from desktop files."""

    homepage = "https://invent.kde.org/frameworks/kservice"
    url = "https://download.kde.org/stable/frameworks/6.32/kservice-6.32.0.tar.xz"

    license("LGPL-2.0-only AND LGPL-2.0-or-later")

    version("6.32.0", sha256="495545ac7120305e3c13d5d1c7760c5607527db5816c6ceedf8c9a623b051e2e")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cmake@3.30:", type="build")
    depends_on("extra-cmake-modules@6.32:", type="build")
    depends_on("gettext", type="build")
    depends_on("kdoctools@6.32:", type="build")
    depends_on("qt-base@6.10:")
    depends_on("kconfig@6.32:")
    depends_on("kcoreaddons@6.32:")
    depends_on("ki18n@6.32:")

    def url_for_version(self, version):
        series = version.up_to(2)
        return f"https://download.kde.org/stable/frameworks/{series}/kservice-{version}.tar.xz"

    def cmake_args(self):
        return [
            self.define("KDE_INSTALL_LIBDIR", "lib"),
            self.define("BUILD_TESTING", self.run_tests),
        ]
