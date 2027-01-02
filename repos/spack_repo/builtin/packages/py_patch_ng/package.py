# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPatchNg(PythonPackage):
    """Library to parse and apply unified diffs."""

    homepage = "https://github.com/conan-io/python-patch"
    pypi = "patch-ng/patch-ng-1.17.4.tar.gz"

    license("MIT")

    version("1.19.1", sha256="036a3cc00134ec53f37e92333958ee75e117f2e62a5ec2b85c7122e5e815c29e")
    version("1.17.4", sha256="627abc5bd723c8b481e96849b9734b10065426224d4d22cd44137004ac0d4ace")

    depends_on("python@3.6:", type=("build", "run"), when="@1.18:")
    depends_on("py-setuptools", type="build")

    def url_for_version(self, version):
        name = "patch_ng" if version >= Version("1.19.1") else "patch-ng"
        return f"https://files.pythonhosted.org/packages/source/p/patch-ng/{name}-{version}.tar.gz"
