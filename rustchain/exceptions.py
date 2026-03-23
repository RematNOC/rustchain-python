class RustChainError(Exception):
    """Base exception class for all RustChain SDK errors"""

class NodeUnreachableError(RustChainError):
    """Raised when the node is unreachable via HTTP"""

class APIError(RustChainError):
    """Raised when the node API returns an error response"""

class ConfigurationError(RustChainError):
    """Raised when SDK configuration is invalid"""
