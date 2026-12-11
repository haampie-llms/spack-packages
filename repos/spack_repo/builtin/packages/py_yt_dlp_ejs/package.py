# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyYtDlpEjs(PythonPackage):
    """External JavaScript for yt-dlp supporting many runtimes."""

    homepage = "https://github.com/yt-dlp/ejs"
    pypi = "yt_dlp_ejs/yt_dlp_ejs-0.3.1.tar.gz"

    license("Unlicense AND MIT AND ISC")

    version("0.9.0", sha256="2a2c83c142f2db31bb088bbd40eb29ea3cd4740d501d7d4d895a7d29f3582561")
    version("0.8.0", sha256="d5fa1639f63b5c4af8d932495f60689d5370f1a095782c944f7f62a303eb104e")
    version("0.4.0", sha256="3c67e0beb6f9f3603fbcb56f425eabaa37c52243d90d20ccbcce1dd941cfbd07")
    version("0.3.1", sha256="7f2119eb02864800f651fa33825ddfe13d152a1f730fa103d9864f091df24227")

    patch("use-release-solver-assets.patch", when="@=0.8.0")

    with when("@=0.8.0"):
        resource(
            name="solver-core",
            url="https://github.com/yt-dlp/ejs/releases/download/0.8.0/yt.solver.core.min.js",
            sha256="18da6ce0758b416e7ae645084f4f8801f9f9d59d6c477c05eaa0ff94ebd8cc00",
            destination="yt_dlp_ejs/yt/solver",
            placement={"yt.solver.core.min.js": "core.min.js"},
            expand=False,
        )
        resource(
            name="solver-library",
            url="https://github.com/yt-dlp/ejs/releases/download/0.8.0/yt.solver.lib.min.js",
            sha256="c55987fe697e5b9ee18830163f7af85327e9bb5c3e674b969d38c8d205eaa577",
            destination="yt_dlp_ejs/yt/solver",
            placement={"yt.solver.lib.min.js": "lib.min.js"},
            expand=False,
        )

    patch("use-release-solver-assets-0.9.0.patch", when="@=0.9.0")

    with when("@=0.9.0"):
        resource(
            name="solver-core",
            url="https://github.com/yt-dlp/ejs/releases/download/0.9.0/yt.solver.core.min.js",
            sha256="0d53402acfb7633a0cef0f7721a4c6afcaf535e69b9929b3735cd91d86b4d304",
            destination="yt_dlp_ejs/yt/solver",
            placement={"yt.solver.core.min.js": "core.min.js"},
            expand=False,
        )
        resource(
            name="solver-library",
            url="https://github.com/yt-dlp/ejs/releases/download/0.9.0/yt.solver.lib.min.js",
            sha256="e6fe4b2737342acc9d89fa5f92d396327f70e4eb440502559dd10698db4eeb92",
            destination="yt_dlp_ejs/yt/solver",
            placement={"yt.solver.lib.min.js": "lib.min.js"},
            expand=False,
        )

    depends_on("python@3.10:", type=("build", "run"))
    depends_on("python@3.11:", when="@0.9:", type=("build", "run"))

    with default_args(type="build"):
        depends_on("py-hatchling@1.27:")
        depends_on("py-hatch-vcs")
        depends_on("npm", when="@:0.4")
