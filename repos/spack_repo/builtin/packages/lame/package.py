# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Lame(AutotoolsPackage):
    """LAME is a high quality MPEG Audio Layer III (MP3) encoder licensed
    under the LGPL."""

    homepage = "https://lame.sourceforge.net/"
    url = "https://download.sourceforge.net/project/lame/lame/3.100/lame-3.100.tar.gz"

    license("LGPL-2.0-or-later")

    version("4.0", sha256="3df5124d5ad3a98312ffd7ba6a9b36230e4f8a3e66d3ce0f425e336c32d216eb")
    version("3.100", sha256="ddfe36cab873794038ae2c1210557ad34857a4b6bdc515785d1da9e175b1da1e")

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated

    depends_on("nasm", type="build")
    depends_on("pkgconfig", type="build", when="@3.101:")
    depends_on("mpg123@1.26.0:", when="@3.101:")

    patch("lame-4.0-include-locale.patch", when="@=4.0")
    patch("lame-4.0-export-hip-finish-pinfo.patch", when="@=4.0")

    def configure_args(self):
        args = ["--enable-mp3rtp", "--disable-static"]
        return args
