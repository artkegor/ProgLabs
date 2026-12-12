from abc import ABC, abstractmethod
from typing import Optional


class ServerConfig:
    def __init__(self) -> None:
        self.cpu_cores: Optional[int] = None
        self.ram_gb: Optional[int] = None
        self.disk_gb: Optional[int] = None

    def __str__(self) -> str:
        return (
            f'Сервер (CPU: {self.cpu_cores} vCPU, '
            f'RAM: {self.ram_gb} ГБ, Диск: {self.disk_gb} ГБ)'
        )


class ConfigBuilder(ABC):
    @abstractmethod
    def reset(self) -> None:
        pass

    @abstractmethod
    def set_cpu(self) -> None:
        pass

    @abstractmethod
    def set_ram(self) -> None:
        pass

    @abstractmethod
    def set_disk(self) -> None:
        pass

    @abstractmethod
    def get_result(self) -> ServerConfig:
        pass


class ProdServerBuilder(ConfigBuilder):
    def __init__(self) -> None:
        self._config = ServerConfig()

    def reset(self) -> None:
        self._config = ServerConfig()

    def set_cpu(self) -> None:
        self._config.cpu_cores = 8

    def set_ram(self) -> None:
        self._config.ram_gb = 32

    def set_disk(self) -> None:
        self._config.disk_gb = 500

    def get_result(self) -> ServerConfig:
        result = self._config
        self.reset()
        return result


class TestServerBuilder(ConfigBuilder):
    def __init__(self) -> None:
        self._config = ServerConfig()

    def reset(self) -> None:
        self._config = ServerConfig()

    def set_cpu(self) -> None:
        self._config.cpu_cores = 2

    def set_ram(self) -> None:
        self._config.ram_gb = 4

    def set_disk(self) -> None:
        self._config.disk_gb = 40

    def get_result(self) -> ServerConfig:
        result = self._config
        self.reset()
        return result


class ConfigDirector:
    def __init__(self, builder: ConfigBuilder) -> None:
        self._builder = builder

    def build(self) -> ServerConfig:
        self._builder.reset()
        self._builder.set_cpu()
        self._builder.set_ram()
        self._builder.set_disk()
        return self._builder.get_result()
