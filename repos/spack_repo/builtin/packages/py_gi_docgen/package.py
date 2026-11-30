# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyGiDocgen(PythonPackage):
    """Generate API reference documentation from GObject introspection data."""

    homepage = "https://gitlab.gnome.org/GNOME/gi-docgen"
    pypi = "gi-docgen/gi_docgen-2026.1.tar.gz"

    license("GPL-3.0-or-later AND Apache-2.0 AND CC0-1.0")

    version("2026.1", sha256="65ac3c4f2b4255d1c616fb8eae55139b6ca10071545ca2272759ffd2ccf2c7b5")

    depends_on("python@3.6:", type=("build", "run"))
    depends_on("py-setuptools", type="build")
    depends_on("py-markdown@3.2:", type=("build", "run"))
    depends_on("py-markupsafe", type=("build", "run"))
    depends_on("py-pygments", type=("build", "run"))
    depends_on("py-jinja2", type=("build", "run"))
    depends_on("py-packaging", type=("build", "run"))
    depends_on("py-tomli", when="^python@:3.10", type=("build", "run"))
    depends_on("py-typogrify", type=("build", "run"))
