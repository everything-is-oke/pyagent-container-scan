"""Docker image security scanner that detects vulnerable packages, exposed secrets, and misconfigured runtimes"""

from .core import ContainerScan

__all__ = ["ContainerScan"]
__version__ = "1.0.0"
