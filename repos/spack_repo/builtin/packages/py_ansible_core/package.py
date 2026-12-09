# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyAnsibleCore(PythonPackage):
    """The Ansible automation engine, command-line tools, and built-in content."""

    homepage = "https://github.com/ansible/ansible"
    pypi = "ansible-core/ansible_core-2.22.1.tar.gz"

    license("GPL-3.0-or-later")

    version("2.22.1", sha256="6e6d1a811f23e811b3279ffc18d856a885647402f60d342276885ba9d5e70475")

    depends_on("python@3.13:", type=("build", "run"))
    depends_on("py-setuptools@77.0.3:84.2.1", type="build")

    with default_args(type=("build", "run")):
        depends_on("py-jinja2@3.1.0:")
        depends_on("py-pyyaml@5.1:")
        depends_on("py-cryptography")
        depends_on("py-packaging")
        depends_on("py-resolvelib@0.8:1")
