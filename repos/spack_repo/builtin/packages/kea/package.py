# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.meson import MesonPackage
from spack_repo.builtin.packages.boost.package import Boost

from spack.package import *


class Kea(AutotoolsPackage, MesonPackage):
    """Modern, open source DHCPv4 & DHCPv6 server."""

    homepage = "https://www.isc.org/kea/"
    url = "https://downloads.isc.org/isc/kea/1.6.2/kea-1.6.2.tar.gz"

    license("MPL-2.0")

    build_system(
        conditional("autotools", when="@:2"),
        conditional("meson", when="@3:"),
        default="meson",
    )

    version(
        "3.2.1",
        sha256="3478220be62b3aa361a2c7f97d5d2989b934f7864e82d4bd17056e1e208b9735",
        url="https://downloads.isc.org/isc/kea/3.2.1/kea-3.2.1.tar.xz",
    )
    version(
        "1.6.2",
        sha256="2af7336027143c3e98d8d1d44165b2c2cbb0252a92bd88f6dd4d2c6adb69d7b5",
        deprecated=True,
    )

    depends_on("cxx", type="build")  # generated

    depends_on("log4cplus")

    with when("build_system=autotools"):
        depends_on("m4", type="build")
        depends_on("autoconf", type="build")
        depends_on("automake", type="build")
        depends_on("libtool", type="build")
        depends_on(Boost.with_default_variants)

    with when("build_system=meson"):
        depends_on("meson@1.3:", type="build")
        depends_on("pkgconfig", type="build")
        depends_on("boost@1.66:")
        conflicts("^boost@:1.68~system")
        depends_on("openssl@1.0.2:")
        depends_on("python", type=("build", "run"))
