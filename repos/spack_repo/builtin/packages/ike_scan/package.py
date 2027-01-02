# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class IkeScan(AutotoolsPackage):
    """Discover and fingerprint IKE hosts (IPsec VPN Servers)."""

    homepage = "https://github.com/royhills/ike-scan"
    url = "https://github.com/royhills/ike-scan/archive/1.9.5.tar.gz"

    license("GPL-2.0-or-later")

    version("1.9.5", sha256="5152bf06ac82d0cadffb93a010ffb6bca7efd35ea169ca7539cf2860ce2b263f")
    version("1.9", sha256="05d15c7172034935d1e46b01dacf1101a293ae0d06c0e14025a4507656f1a7b6")

    depends_on("c", type="build")  # generated

    with default_args(type="build", when="@1.9.1:"):
        depends_on("autoconf")
        depends_on("automake")
        depends_on("libtool")
        depends_on("m4")

    def url_for_version(self, version):
        if version <= Version("1.9"):
            return f"https://github.com/royhills/ike-scan/releases/download/{version}/ike-scan-{version}.tar.gz"
        return f"https://github.com/royhills/ike-scan/archive/{version}.tar.gz"

    @when("@1.9.1:")
    def patch(self):
        # implicit int is an error since gcc 14
        filter_file(r"^main\(\) {", "int main() {", "acinclude.m4")
