# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.makefile import MakefilePackage

from spack.package import *


class Libsepol(MakefilePackage):
    """SELinux library and tools for manipulating binary security policies."""

    homepage = "https://github.com/SELinuxProject/selinux"
    url = "https://github.com/SELinuxProject/selinux/releases/download/v3.12/libsepol-3.12.tar.gz"

    license("LGPL-2.1-or-later")

    version("3.12", sha256="f9dfe54886e4ed171568ffda2a3592312191fa6c021aa50523c626fbc9e30c77")
    version(
        "3.11",
        sha256="79f3d2c88f44b7eb5cf54d9792e03232297e17f97a179163f2750099a00f164d",
        url="https://github.com/SELinuxProject/selinux/releases/download/3.11/libsepol-3.11.tar.gz",
    )

    depends_on("c", type="build")
    depends_on("flex", type="build")
    depends_on("coreutils+gprefix", type="build", when="platform=darwin")

    def setup_build_environment(self, env):
        env.set("PREFIX", self.prefix)
        env.set("SHLIBDIR", self.prefix.lib)
