class OllamaError(Exception):
    pass

class OllamaConnectionError(OllamaError):
    pass

class OllamaTimeoutError(OllamaError):
    pass

class OllamaHTTPError(OllamaError):
    pass

class OllamaRequestError(OllamaError):
    pass

class OllamaResponseError(OllamaError):
    pass