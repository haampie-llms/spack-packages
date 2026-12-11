# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.makefile import MakefilePackage

from spack.package import *


class Scdoc(MakefilePackage):
    """Generate manual pages from a simple markup language."""

    homepage = "https://git.sr.ht/~sircmpwn/scdoc"
    url = "https://git.sr.ht/~sircmpwn/scdoc/archive/1.11.5.tar.gz"

    license("MIT")

    version("1.11.5", sha256="98780bbdf16c1bce89ef3a8c0f537ac6e4ea77087b609e7698857614488a2a62")

    depends_on("c", type="build")

    @property
    def build_targets(self):
        return ["PREFIX={0}".format(self.prefix)]

    @property
    def install_targets(self):
        return ["install", "PREFIX={0}".format(self.prefix)]
