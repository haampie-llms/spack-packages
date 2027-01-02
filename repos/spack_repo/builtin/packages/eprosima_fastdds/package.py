# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class EprosimaFastdds(CMakePackage):
    """eprosima Fast DDS (formerly Fast RTPS) is a C++ implementation of the DDS
    (Data Distribution Service) standard of the OMG (Object Management Group).
    eProsima Fast DDS implements the RTPS (Real Time Publish Subscribe) protocol,
    which provides publisher-subscriber communications over unreliable transports
    such as UDP, as defined and maintained by the Object Management Group (OMG) consortium."""

    homepage = "https://www.eprosima.com/"
    url = "https://github.com/eProsima/Fast-DDS/archive/v2.10.1.tar.gz"

    license("Apache-2.0")

    version("2.10.1", sha256="2cc2682db5dc7e87684b7f23166e2f32faf8d5c4b4a8c94c6c21211a8a38f553")

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated

    patch(
        "https://github.com/eProsima/Fast-DDS/commit/add29f42591fe3d785df727aea128f250040834f.patch?full_index=1",
        sha256="262f86f0313af1b6c800376cd6512fd17882b0755201484641bb2a703d59cc3a",
        when="@2.10.1",
    )

    depends_on("asio")
    depends_on("asio@:1.32", when="@:2.10")
    depends_on("tinyxml2+shared")
    depends_on("openssl")
    depends_on("openssl@:3", when="@:2.10")
    depends_on("foonathan-memory")
    depends_on("eprosima-fastcdr@:1", when="@:2.10")
