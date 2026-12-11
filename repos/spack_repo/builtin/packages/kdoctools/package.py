# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Kdoctools(CMakePackage):
    """KDE Frameworks utilities for building DocBook documentation."""

    homepage = "https://invent.kde.org/frameworks/kdoctools"
    url = "https://download.kde.org/stable/frameworks/6.32/kdoctools-6.32.0.tar.xz"

    license("GPL-2.0-or-later AND LGPL-2.1-only AND LGPL-2.1-or-later")

    version("6.32.0", sha256="431b6cb8c419576ed86d38a2488db35c26b720abf7b6f9bc2cfd28056229a10d")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cmake@3.30:", type="build")
    depends_on("extra-cmake-modules@6.32:", type="build")
    depends_on("gettext", type="build")
    depends_on("perl", type="build")
    depends_on("perl-uri", type="build")
    depends_on("docbook-xml@4.5", type=("build", "run"))
    depends_on("docbook-xsl", type=("build", "run"))
    depends_on("karchive@6.32:")
    depends_on("ki18n@6.32:")
    depends_on("libxml2")
    depends_on("libxslt")
    depends_on("qt-base@6.10:")

    def url_for_version(self, version):
        series = version.up_to(2)
        return f"https://download.kde.org/stable/frameworks/{series}/kdoctools-{version}.tar.xz"

    def cmake_args(self):
        return [
            self.define("KDE_INSTALL_LIBDIR", "lib"),
            self.define("BUILD_TESTING", self.run_tests),
            self.define("PERL_EXECUTABLE", self.spec["perl"].command.path),
            self.define("DocBookXML4_DTD_DIR", self.spec["docbook-xml"].prefix),
            self.define("DocBookXSL_DIR", self.spec["docbook-xsl"].prefix),
        ]
