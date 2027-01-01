# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Ctpl(AutotoolsPackage):
    """CTPL is a template engine library written in C and distributed
    under the terms of the GNU GPL."""

    homepage = "https://github.com/b4n/ctpl"
    url = "https://github.com/b4n/ctpl/archive/refs/tags/v0.3.5.tar.gz"

    license("GPL-3.0-only")

    version("0.3.5", sha256="ae60c79316c6dc3a2935d906b8a911ce4188e8638b6e9b65fc6c04a5ca6bcdda")
    version("0.3", sha256="034875ba8e1ce87b7ee85bc7146a6a2b2a6ac0518482b36d65eb67dd09c03d0a")

    depends_on("c", type="build")  # generated

    depends_on("autoconf", type="build")
    depends_on("automake", type="build")
    depends_on("libtool", type="build")
    depends_on("m4", type="build")
    depends_on("gettext", type="build")
    depends_on("gtk-doc")
    depends_on("glib@2.10:")

    def url_for_version(self, version):
        if version == Version("0.3"):
            return "https://github.com/b4n/ctpl/archive/0.3.tar.gz"
        return f"https://github.com/b4n/ctpl/archive/refs/tags/v{version}.tar.gz"

    def autoreconf(self, spec, prefix):
        bash = which("bash", required=True)
        bash("./autogen.sh")
