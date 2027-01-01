# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.maven import MavenPackage

from spack.package import *


class Jansi(MavenPackage):
    """Jansi is a small java library that allows you to use
    ANSI escape codes to format your console output which
    works even on Windows."""

    homepage = "https://fusesource.github.io/jansi/"
    url = "https://github.com/fusesource/jansi/archive/jansi-2.4.3.tar.gz"

    license("Apache-2.0")

    version("2.4.3", sha256="2a1f5db720a179c7d6c447d1aa871633f0d63158d19ee3b396eadd600952e588")
    version("1.18", sha256="73cd47ecf370a33c6e76afb5d9a8abf99489361d7bd191781dbd9b7efd082aa5")
    version("1.17.1", sha256="3d7280eb14edc82e480d66b225470ed6a1da5c5afa4faeab7804a1f15e53b2cd")
    version("1.17", sha256="aa30765df4912d8bc1a00b1cb9e50b3534c060dec84f35f1d0c6fbf40ad71b67")
    version("1.16", sha256="5f600cfa151367e029baa9ce33491059575945791ff9db82b8df8d4848187086")
    version("1.15", sha256="620c59deea17408eeddbe398d3638d7c9971de1807e494eb33fdf8c994b95104")

    depends_on("java@8", type=("build", "run"), when="@:1")
    depends_on("java@11:", type="build", when="@2.4.1:")
    depends_on("java@8:", type="run", when="@2.4.1:")

    def url_for_version(self, version):
        if version < Version("2"):
            return f"https://github.com/fusesource/jansi/archive/jansi-project-{version}.tar.gz"
        return f"https://github.com/fusesource/jansi/archive/jansi-{version}.tar.gz"

    def build_args(self):
        # the formatter that upstream runs in every build depends on javac internals
        return ["-Dspotless.apply.skip=true"] if self.spec.satisfies("@2.4.1:") else []
