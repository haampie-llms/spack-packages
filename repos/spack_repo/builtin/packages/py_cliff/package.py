# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyCliff(PythonPackage):
    """An extensible framework for building command-line applications."""

    homepage = "https://docs.openstack.org/cliff/"
    pypi = "cliff/cliff-4.17.0.tar.gz"

    license("Apache-2.0")

    version("4.17.0", sha256="3ad61eee415a48784b42d88bdae4e17eef2a704ef64dbc529bb7936f68f0a200")

    depends_on("python@3.11:", type=("build", "run"))
    depends_on("py-pbr@6.1.1:", type="build")
    depends_on("py-autopage@0.4.0:", type=("build", "run"))
    depends_on("py-cmd2@4.0.0:", type=("build", "run"))
    depends_on("py-prettytable@0.7.2:", type=("build", "run"))
    depends_on("py-pyyaml@3.12:", type=("build", "run"))
    depends_on("py-stevedore@5.6.0:", type=("build", "run"))
