# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Yajl(CMakePackage):
    """Yet Another JSON Library (YAJL)"""

    homepage = "https://lloyd.github.io/yajl/"
    url = "https://github.com/lloyd/yajl/archive/refs/tags/2.1.0.zip"
    git = "https://github.com/lloyd/yajl.git"

    license("MIT")

    version("develop", branch="master")
    version("2.1.0", sha256="7458c4ed10ebe52c54f57e741bbfde69c73495e76e0f6a45d6d1986cf24794bc")

    depends_on("c", type="build")

    # CVE-2017-16516
    patch(
        "https://github.com/rtobar/yajl/commit/29776e34c226988935f4eb82991c611ba8b153b9.patch?full_index=1",
        sha256="e28bf1617d114672edb3091f315c3302472287d02850ddf8785559f9d8a0fa91",
    )
    # CVE-2022-24795
    patch(
        "https://github.com/rtobar/yajl/commit/9fd851460dde6655f19f17bf551dcef125102a4c.patch?full_index=1",
        sha256="b14128a9681b360500397dded81c109fc44e7c073033f98bf7fe0766020b14ec",
    )
    # CVE-2023-33460
    patch(
        "https://github.com/rtobar/yajl/commit/1db6a0345c59970c4a647c0df00d0d5cbfd42fe3.patch?full_index=1",
        sha256="6279cc2c224395990e5ee8b3cb20e9d530cc8e1779e1b5b2c0a2c89fba5940c3",
    )
    # CMake 4 support
    patch(
        "https://github.com/rtobar/yajl/commit/dd88e2ea2fc3f045722f6fee362af2643b5394f5.patch?full_index=1",
        sha256="e1dd3eaa5a75147f29838381e38bece0b98c4ccdd9d6319fa7216d0bba522bb1",
    )
