# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Fdupes(AutotoolsPackage):
    """FDUPES is a program for identifying or deleting duplicate files
    residing within specified directories."""

    homepage = "https://github.com/adrianlopezroche/fdupes"
    url = "https://github.com/adrianlopezroche/fdupes/releases/download/v2.1.2/fdupes-2.1.2.tar.gz"

    maintainers("michaelkuhn")

    license("MIT")

    version("2.4.0", sha256="527b27a39d031dcbe1d29a220b3423228c28366c2412887eb72c25473d7b1736")
    version("2.2.1", sha256="846bb79ca3f0157856aa93ed50b49217feb68e1b35226193b6bc578be0c5698d")
    version("2.1.2", sha256="cd5cb53b6d898cf20f19b57b81114a5b263cc1149cd0da3104578b083b2837bd")

    variant("ncurses", default=True, description="ncurses support")

    depends_on("c", type="build")  # generated

    depends_on("ncurses", when="+ncurses")
    depends_on("pcre2+multibyte", when="+ncurses")
    depends_on("pkgconfig", when="+ncurses", type="build")
    depends_on("sqlite", when="@2.3:")

    def configure_args(self):
        return self.with_or_without("ncurses")
