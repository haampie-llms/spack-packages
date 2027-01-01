# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Hstr(AutotoolsPackage):
    """hstr(hh) is a shell history suggest box for Bash and Zsh,
    which enables easy viewing, searching and using
    your command history."""

    homepage = "https://github.com/dvorka/hstr"
    url = "https://github.com/dvorka/hstr/archive/v3.3.tar.gz"

    license("Apache-2.0")

    version("3.3", sha256="3ed81ff74995c5984ce0dcaec7f27afe6256632a96ada809a6c41f9b46abcdf6")
    version("1.22", sha256="384fee04e4c80a1964dcf443131c1da4a20dd474fb48132a51d3de0a946ba996")

    depends_on("c", type="build")  # generated

    depends_on("autoconf", type="build")
    depends_on("automake", type="build")
    depends_on("libtool", type="build")
    depends_on("m4", type="build")
    depends_on("pkgconfig", type="build")
    depends_on("ncurses")
    depends_on("ncurses@5.9", when="@:1")
    depends_on("readline")

    def url_for_version(self, version):
        if version < Version("3.2"):
            return f"https://github.com/dvorka/hstr/archive/{version}.tar.gz"
        return f"https://github.com/dvorka/hstr/archive/v{version}.tar.gz"

    def configure_args(self):
        args = []
        if self.spec.satisfies("@3.3:"):
            args.append(f"LIBS={self.spec['ncurses:wide'].libs.link_flags}")
            args.append(
                f"--with-bash-completion-dir={self.prefix.share}/bash-completion/completions"
            )
        return args
