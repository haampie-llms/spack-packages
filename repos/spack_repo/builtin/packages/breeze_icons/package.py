# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class BreezeIcons(CMakePackage):
    """The KDE Breeze light and dark icon themes and Qt resource library."""

    homepage = "https://invent.kde.org/frameworks/breeze-icons"
    url = "https://download.kde.org/stable/frameworks/6.32/breeze-icons-6.32.0.tar.xz"

    license("LGPL-3.0-or-later AND LGPL-2.1-or-later")

    version("6.32.0", sha256="3e14087f180ece104dbf9cb23f2c7140759b9dd7c35d8d9defdfcfdee538628f")

    variant("generate_icons", default=True, description="Generate the 24-pixel versions of icons")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cmake@3.30:", type="build")
    depends_on("extra-cmake-modules@6.32:", type="build")
    depends_on("qt-base@6.10:+gui")
    depends_on("python@3:", when="+generate_icons", type="build")
    depends_on("py-lxml", when="+generate_icons", type="build")

    def url_for_version(self, version):
        series = version.up_to(2)
        return f"https://download.kde.org/stable/frameworks/{series}/breeze-icons-{version}.tar.xz"

    def cmake_args(self):
        return [
            self.define("KDE_INSTALL_LIBDIR", "lib"),
            self.define("BUILD_TESTING", self.run_tests),
            self.define_from_variant("WITH_ICON_GENERATION", "generate_icons"),
        ]

    def setup_run_environment(self, env):
        env.prepend_path("XDG_DATA_DIRS", self.prefix.share)
