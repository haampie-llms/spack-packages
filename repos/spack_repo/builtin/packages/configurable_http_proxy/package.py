# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.generic import Package

from spack.package import *


class ConfigurableHttpProxy(Package):
    """An HTTP proxy with a REST API for updating routes."""

    homepage = "https://github.com/jupyterhub/configurable-http-proxy"
    url = "https://registry.npmjs.org/configurable-http-proxy/-/configurable-http-proxy-5.4.0.tgz"

    license("BSD-3-Clause")

    version("5.4.0", sha256="de3b581394c8349ae1f9dc0899453a59b63d35f9de7987ac778d3afa8e8c532a")

    depends_on("node-js@22.12:", type="run")

    # Production dependencies from the v5.4.0 package-lock.json.
    for module_path, archive_url, digest in (
        (
            "node_modules/@colors/colors",
            "https://registry.npmjs.org/@colors/colors/-/colors-1.6.1.tgz",
            "7c13d093c7dc82ad9b024da4fd31cd480da6cbae65a0c492efb897e34bd73929",
        ),
        (
            "node_modules/@dabh/diagnostics",
            "https://registry.npmjs.org/@dabh/diagnostics/-/diagnostics-2.0.9.tgz",
            "c2741b20e37a5916d1e934cc577f450fa1b0af10d516740f4e55c26fe6819b86",
        ),
        (
            "node_modules/@opentelemetry/api",
            "https://registry.npmjs.org/@opentelemetry/api/-/api-1.10.0.tgz",
            "d23732a83d91a563ee223c44c81d231ad6d5123563fb12642e9272adc5d86dd9",
        ),
        (
            "node_modules/@so-ric/colorspace",
            "https://registry.npmjs.org/@so-ric/colorspace/-/colorspace-1.1.6.tgz",
            "e7baa57117e16c2347e26e3c7c356f711ecfd32572ec597a8c33487590cc27fa",
        ),
        (
            "node_modules/@types/triple-beam",
            "https://registry.npmjs.org/@types/triple-beam/-/triple-beam-1.3.5.tgz",
            "48eddf486ecdfe266921c42543a89b63323a2e22f59b8151f9266eec82da23c2",
        ),
        (
            "node_modules/async",
            "https://registry.npmjs.org/async/-/async-3.2.6.tgz",
            "6bb45cfba08cd2eea39eb3ce6eaa94113070fe137ec0bd4a9f122be9a0250e6f",
        ),
        (
            "node_modules/bintrees",
            "https://registry.npmjs.org/bintrees/-/bintrees-1.0.2.tgz",
            "54afcd9891fc91b1421717455ce3ba5fa3e639ac33dd3fc0c796ee93f0f2cc3a",
        ),
        (
            "node_modules/color",
            "https://registry.npmjs.org/color/-/color-5.0.3.tgz",
            "4e763a3e3a83462779c5f7aca532bad119101190cba52dedac753a1a43d31c51",
        ),
        (
            "node_modules/color-convert",
            "https://registry.npmjs.org/color-convert/-/color-convert-3.1.3.tgz",
            "0b484d5fc8b8104e1f6a65fa83f87af79cfd9f2e6094559476092ea6bce011c3",
        ),
        (
            "node_modules/color-name",
            "https://registry.npmjs.org/color-name/-/color-name-2.1.1.tgz",
            "94fd34b8f6b573fd0a4a07f5f029beaf2c8ee9a2b7cd0d47fdd6c95c89b50125",
        ),
        (
            "node_modules/color-string",
            "https://registry.npmjs.org/color-string/-/color-string-2.1.4.tgz",
            "8d2ce81ed139eaf39d209aa7f494a205b42e8a9b029ff254ed013503b7ddf925",
        ),
        (
            "node_modules/commander",
            "https://registry.npmjs.org/commander/-/commander-15.0.0.tgz",
            "632c1e039b31e98fa79c4fae5b10a5ffbbf9df0f21c9ffb3d74e95734b30696f",
        ),
        (
            "node_modules/debug",
            "https://registry.npmjs.org/debug/-/debug-4.4.3.tgz",
            "89c1ac9c946ee8905a875837114528e97eeae35e03be3190584b2216af43e4a7",
        ),
        (
            "node_modules/enabled",
            "https://registry.npmjs.org/enabled/-/enabled-2.0.0.tgz",
            "6fa6f03316c092183a03ec7bdc198ac92df4e622029b59472db2320352c7cd3c",
        ),
        (
            "node_modules/fecha",
            "https://registry.npmjs.org/fecha/-/fecha-4.2.3.tgz",
            "d41ef3f7fd17cc5a1725aab659600af53ece2b886ea5fd66eac7d25a523a07a8",
        ),
        (
            "node_modules/fn.name",
            "https://registry.npmjs.org/fn.name/-/fn.name-1.1.0.tgz",
            "3f24571e02f409eb1d6a6f903416660956ce947e0b51e0ace2d87afcbc11e8d7",
        ),
        (
            "node_modules/follow-redirects",
            "https://registry.npmjs.org/follow-redirects/-/follow-redirects-1.16.2.tgz",
            "97926c99452df68ec21aa3d518101b6d93a803652d6e1e7d70b273a8930224c8",
        ),
        (
            "node_modules/http-proxy-3",
            "https://registry.npmjs.org/http-proxy-3/-/http-proxy-3-2.0.2.tgz",
            "502858901743eef9681cd3e2a8687f09016fada02ba27b64934035314a7116d5",
        ),
        (
            "node_modules/inherits",
            "https://registry.npmjs.org/inherits/-/inherits-2.0.4.tgz",
            "d94dbc6c1bb3c5ac0fb12a73ade187108fc60de273a1b754f55044eb5e24afaf",
        ),
        (
            "node_modules/is-stream",
            "https://registry.npmjs.org/is-stream/-/is-stream-2.0.1.tgz",
            "3501ff72a20b78f1a2170a4982d82d9a71d16b99a935bec9787f1c486d61b6d7",
        ),
        (
            "node_modules/kuler",
            "https://registry.npmjs.org/kuler/-/kuler-2.0.0.tgz",
            "6691916c94f0437f196fdcb8a2231ab94c7044f8bf5c392bb8bb6d57fe8626f4",
        ),
        (
            "node_modules/logform",
            "https://registry.npmjs.org/logform/-/logform-2.7.0.tgz",
            "74d5ee1702ae02992588c8cc672a832a5b642e6203795d9055ba9150c1f6ee45",
        ),
        (
            "node_modules/logform/node_modules/@colors/colors",
            "https://registry.npmjs.org/@colors/colors/-/colors-1.6.0.tgz",
            "dfbccde5e78ebf5755a3fb9577ab699911e340520c4de2a20a738c72f56e008f",
        ),
        (
            "node_modules/ms",
            "https://registry.npmjs.org/ms/-/ms-2.1.3.tgz",
            "f6616e15e530ed552f9daa2d3ce71963947c6bc7c98c9b64fd3e673fd02622c6",
        ),
        (
            "node_modules/one-time",
            "https://registry.npmjs.org/one-time/-/one-time-1.0.0.tgz",
            "db005ddf45aa90216e91515d97b51a56d32454c14673ced57bbbc143aef45d4f",
        ),
        (
            "node_modules/prom-client",
            "https://registry.npmjs.org/prom-client/-/prom-client-15.1.3.tgz",
            "c45c6ca10b033c82df1d9491520c6cfebbd3047a4b4aefb1a1ed0b3431c278b4",
        ),
        (
            "node_modules/readable-stream",
            "https://registry.npmjs.org/readable-stream/-/readable-stream-3.6.2.tgz",
            "edd866c05e318aa9c091763eebdd4207409b7a7648be19c5317a96047305ab5d",
        ),
        (
            "node_modules/safe-buffer",
            "https://registry.npmjs.org/safe-buffer/-/safe-buffer-5.2.1.tgz",
            "5d181804516c4a693a384272a7bd0e42d17e0d4b301ccfbe408669ccafdcb3e8",
        ),
        (
            "node_modules/safe-stable-stringify",
            "https://registry.npmjs.org/safe-stable-stringify/-/safe-stable-stringify-2.5.0.tgz",
            "acf5b4e0f8e5f0bfd9479eae41a6dd90e175d89eecd98fe1c834eab602073e91",
        ),
        (
            "node_modules/stack-trace",
            "https://registry.npmjs.org/stack-trace/-/stack-trace-0.0.10.tgz",
            "71e0893a625d234c68481c334ca127ef6c5521eaa3d49d743801f8d83b775f5f",
        ),
        (
            "node_modules/string_decoder",
            "https://registry.npmjs.org/string_decoder/-/string_decoder-1.3.0.tgz",
            "7d036900940345e423538371ae45b23bfaf4b454bc398c6ba604063b0597b3ad",
        ),
        (
            "node_modules/tdigest",
            "https://registry.npmjs.org/tdigest/-/tdigest-0.1.3.tgz",
            "e2d4670d9deec475ac57cfd0373c91b523255c52129611c2dec7262a71c198e9",
        ),
        (
            "node_modules/text-hex",
            "https://registry.npmjs.org/text-hex/-/text-hex-1.0.0.tgz",
            "4a61a9ab5d64571fa55c93bdea194806ba83504898272dcb0176d929abaef003",
        ),
        (
            "node_modules/triple-beam",
            "https://registry.npmjs.org/triple-beam/-/triple-beam-1.4.1.tgz",
            "57fcb3a35722040def92c065bf84f1d86ec61714c8e4d149dc1e4364e1f08531",
        ),
        (
            "node_modules/util-deprecate",
            "https://registry.npmjs.org/util-deprecate/-/util-deprecate-1.0.2.tgz",
            "79a1de983c1b393180c47456d6b73caab278a00ea6e37d5c6675f2dcdec2a3e5",
        ),
        (
            "node_modules/winston",
            "https://registry.npmjs.org/winston/-/winston-3.19.0.tgz",
            "4183f422c69153b58b8595d3ec06c523087ca1a978006e1a6db63e199c18748e",
        ),
        (
            "node_modules/winston-transport",
            "https://registry.npmjs.org/winston-transport/-/winston-transport-4.9.0.tgz",
            "6bb5ba79e914ffc58cb5278e08d48602db28a84fa89902a1559cbad55d0a829d",
        ),
    ):
        destination, module_name = module_path.rsplit("/", 1)
        resource(
            name=module_path[len("node_modules/") :].replace("@", "").replace("/", "-"),
            url=archive_url,
            sha256=digest,
            destination=destination,
            placement={"": module_name},
            when="@=5.4.0",
        )

    def install(self, spec, prefix):
        module = prefix.lib.node_modules.join("configurable-http-proxy")
        mkdirp(module, prefix.bin)
        install("LICENSE", module)
        install("README.md", module)
        install("package.json", module)
        install("index.js", module)
        install_tree("bin", module.bin)
        install_tree("lib", module.lib)
        install_tree("node_modules", module.node_modules)

        cli = module.bin.join("configurable-http-proxy")
        filter_file(r"^#!/usr/bin/env node$", f"#!{spec['node-js'].prefix.bin.node}", cli)
        symlink(cli, prefix.bin.join("configurable-http-proxy"))
