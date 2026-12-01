import metricq

from .sysinfo_source import SysinfoSource
from .version import version as client_version


@metricq.cli.command(default_token="source-sysinfo", client_version=client_version)
def run(server: str, token: str) -> None:
    src = SysinfoSource(token=token, url=server)
    src.run()
