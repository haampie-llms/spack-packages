# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyHttpbin(PythonPackage):
    """HTTP Request and Response Service"""

    homepage = "https://github.com/psf/httpbin"
    pypi = "httpbin/httpbin-0.7.0.tar.gz"

    license("0BSD")

    version("0.10.4", sha256="6023a5a2e8fb8e91abdd6d34d1f1f455092f97d567c25600e1b48ee1178aa738")
    version("0.7.0", sha256="cbb37790c91575f4f15757f42ad41d9f729eb227d5edbe89e4ec175486db8dfa")
    version("0.5.0", sha256="79fbc5d27e4194ea908b0fa18e09a59d95d287c91667aa69bcd010342d1589b5")

    depends_on("py-setuptools", type="build")

    with default_args(type=("build", "run")):
        depends_on("python@3.8:", when="@0.10.4:")
        depends_on("py-brotlicffi", when="@0.10.4:")
        depends_on("py-decorator")
        depends_on("py-flask@2.2.4:", when="@0.10.4:")
        depends_on("py-flask")
        depends_on("py-greenlet@3:", when="@0.10.4: ^python@3.12:")
        depends_on("py-greenlet@:2", when="@0.10.4: ^python@:3.11")
        depends_on("py-six")
        depends_on("py-werkzeug@2.2.2:", when="@0.10.4:")
        depends_on("py-werkzeug@0.14.1:")

        # Historical dependencies
        depends_on("py-brotlipy", when="@:0.7")
        depends_on("py-itsdangerous", when="@:0.7")
        depends_on("py-markupsafe", when="@:0.7")
        depends_on("py-raven+flask", when="@:0.7")

    # werkzeug.wrappers.BaseResponse
    conflicts("^py-werkzeug@2.1:", when="@:0.7")
