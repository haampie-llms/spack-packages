# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.makefile import MakefilePackage

from spack.package import *


class Libselinux(MakefilePackage):
    """Userspace library and tools for interacting with SELinux on Linux."""

    homepage = "https://github.com/SELinuxProject/selinux"
    url = "https://github.com/SELinuxProject/selinux/releases/download/3.11/libselinux-3.11.tar.gz"

    license("Public-Domain")

    version(
        "3.12",
        sha256="ba3734aca752ddb6cd53cd9f666e7582ee2f55ba8163a09c2c493d0377ac1b49",
        url="https://github.com/SELinuxProject/selinux/releases/download/v3.12/libselinux-3.12.tar.gz",
    )
    version("3.11", sha256="73d419c6e20e874adaa4019372cbd097eecf4d276e13f27ec5e67d35c0bd203c")

    requires("platform=linux")

    depends_on("c", type="build")
    depends_on("pkgconfig", type="build")
    depends_on("libsepol")
    depends_on("pcre2")

    def setup_build_environment(self, env):
        env.set("PREFIX", self.prefix)
        env.set("SHLIBDIR", self.prefix.lib)
        # The C targets otherwise query the version of the optional Python interpreter.
        env.set("PYPREFIX", "")
